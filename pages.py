"""Page Object Model classes for Spotify Web."""
from __future__ import annotations

from pathlib import Path

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = "https://open.spotify.com"
SCREENSHOT_DIR = Path(__file__).resolve().parent / "screenshots"
SCREENSHOT_DIR.mkdir(exist_ok=True)


class SpotifyBasePage:
    """Base page with common browser actions."""

    URL = BASE_URL

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self):
        self.driver.get(self.URL)
        return self

    def get_title(self) -> str:
        return self.driver.title

    def take_screenshot(self, name: str) -> str:
        path = SCREENSHOT_DIR / f"{name}.png"
        self.driver.save_screenshot(str(path))
        return str(path)

    def scroll_to_element(self, locator: tuple):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({behavior: 'instant', block: 'center'});",
            element,
        )
        return element


class SpotifyLoginPage(SpotifyBasePage):
    """Spotify login page."""

    LOGIN_URL = "https://accounts.spotify.com/login"

    EMAIL_INPUT = (By.ID, "login-username")
    PASSWORD_INPUT = (By.ID, "login-password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-testid='login-error-message']")

    def open_login(self):
        self.driver.get(self.LOGIN_URL)
        return self

    def enter_email(self, email: str):
        field = self.wait.until(EC.element_to_be_clickable(self.EMAIL_INPUT))
        field.clear()
        field.send_keys(email)
        return self

    def enter_password(self, password: str):
        field = self.wait.until(EC.element_to_be_clickable(self.PASSWORD_INPUT))
        field.clear()
        field.send_keys(password)
        return self

    def click_login(self):
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()
        return self

    def get_error_text(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE)).text


class SpotifySearchPage(SpotifyBasePage):
    """Spotify search page."""

    SEARCH_URL = f"{BASE_URL}/search"

    SEARCH_INPUT = (By.CSS_SELECTOR, "input[data-testid='search-input']")
    FIRST_RESULT = (By.CSS_SELECTOR, "[data-testid='tracklist-row']:first-child")
    CATEGORY_CARDS = (By.CSS_SELECTOR, "[data-testid='browse-card']")

    def open_search(self):
        self.driver.get(self.SEARCH_URL)
        return self

    def enter_search_query(self, query: str):
        field = self.wait.until(EC.element_to_be_clickable(self.SEARCH_INPUT))
        field.clear()
        field.send_keys(query)
        return self

    def submit_search(self):
        self.driver.find_element(*self.SEARCH_INPUT).send_keys(Keys.RETURN)
        return self

    def has_results(self) -> bool:
        try:
            self.wait.until(EC.presence_of_element_located(self.FIRST_RESULT))
            return True
        except Exception:
            return False

    def get_categories_count(self) -> int:
        return len(self.driver.find_elements(*self.CATEGORY_CARDS))
