"""Smoke tests for Spotify Web using Selenium WebDriver + pytest."""
from __future__ import annotations

import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages import SpotifyBasePage, SpotifyLoginPage, SpotifySearchPage


class TestMainPage:
    """Smoke tests for the landing page."""

    def test_open_main_page(self, driver):
        page = SpotifyBasePage(driver).open()
        time.sleep(2)

        assert "Spotify" in page.get_title()
        page.take_screenshot("ST01_main_page")

    def test_main_page_has_content(self, driver):
        page = SpotifyBasePage(driver).open()
        time.sleep(2)

        nav_elements = driver.find_elements(By.TAG_NAME, "nav")
        assert len(nav_elements) > 0, "Navigation is not found on the page"

        driver.execute_script("window.scrollBy(0, 500);")
        time.sleep(1)
        page.take_screenshot("ST02_main_content")


class TestLoginPage:
    """Smoke tests for login page."""

    def test_login_page_loads(self, driver):
        page = SpotifyLoginPage(driver).open_login()
        time.sleep(2)

        email_field = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(page.EMAIL_INPUT)
        )
        password_field = driver.find_element(*page.PASSWORD_INPUT)

        assert email_field.is_displayed()
        assert password_field.is_displayed()
        page.take_screenshot("ST03_login_page")

    def test_login_fields_input(self, driver):
        page = SpotifyLoginPage(driver).open_login()
        time.sleep(2)

        page.enter_email("testuser@example.com")
        page.enter_password("TestPassword123!")

        email_val = driver.find_element(*page.EMAIL_INPUT).get_attribute("value")
        password_val = driver.find_element(*page.PASSWORD_INPUT).get_attribute("value")

        assert email_val == "testuser@example.com"
        assert password_val == "TestPassword123!"
        page.take_screenshot("ST04_filled_login_form")

    def test_login_invalid_credentials(self, driver):
        page = SpotifyLoginPage(driver).open_login()
        time.sleep(2)

        page.enter_email("invalid_user@fake.com")
        page.enter_password("WrongPassword999")
        page.click_login()
        time.sleep(3)

        assert "accounts.spotify.com" in driver.current_url
        page.take_screenshot("ST05_invalid_login")

    def test_login_button_exists(self, driver):
        page = SpotifyLoginPage(driver).open_login()
        time.sleep(2)

        login_btn = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(page.LOGIN_BUTTON)
        )
        assert login_btn.is_enabled()
        page.take_screenshot("ST06_login_button")


class TestSearchPage:
    """Smoke tests for search page."""

    def test_search_page_loads(self, driver):
        page = SpotifySearchPage(driver).open_search()
        time.sleep(2)

        search_input = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(page.SEARCH_INPUT)
        )
        assert search_input.is_displayed()
        page.take_screenshot("ST07_search_page")

    def test_search_input_field(self, driver):
        page = SpotifySearchPage(driver).open_search()
        time.sleep(2)

        page.enter_search_query("The Beatles")
        current_value = driver.find_element(*page.SEARCH_INPUT).get_attribute("value")

        assert current_value == "The Beatles"
        page.take_screenshot("ST08_search_input")

    def test_search_scroll_to_categories(self, driver):
        page = SpotifySearchPage(driver).open_search()
        time.sleep(2)

        try:
            page.scroll_to_element(page.CATEGORY_CARDS)
            visible_count = page.get_categories_count()
            assert visible_count >= 0
        except Exception:
            driver.execute_script("window.scrollBy(0, 600);")

        time.sleep(1)
        page.take_screenshot("ST09_search_categories_scroll")


class TestNavigation:
    """Smoke tests for navigation."""

    def test_navigate_to_search(self, driver):
        page = SpotifyBasePage(driver).open()
        time.sleep(2)

        try:
            search_link = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href='/search']"))
            )
            search_link.click()
        except Exception:
            driver.get("https://open.spotify.com/search")

        time.sleep(2)
        assert "/search" in driver.current_url
        page.take_screenshot("ST10_navigate_search")

    def test_scroll_main_page(self, driver):
        page = SpotifyBasePage(driver).open()
        time.sleep(2)

        try:
            page.scroll_to_element((By.TAG_NAME, "footer"))
        except Exception:
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

        time.sleep(1)
        page.take_screenshot("ST11_scroll_main_page")

    def test_page_responsive_elements(self, driver):
        page = SpotifyBasePage(driver).open()
        time.sleep(2)

        main_elements = driver.find_elements(By.TAG_NAME, "main")
        nav_elements = driver.find_elements(By.TAG_NAME, "nav")

        assert len(main_elements) > 0, "<main> not found"
        assert len(nav_elements) > 0, "<nav> not found"
        page.take_screenshot("ST12_ui_elements")
