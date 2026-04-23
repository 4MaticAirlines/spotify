"""Pytest configuration and Selenium WebDriver fixtures for Spotify smoke tests."""
from __future__ import annotations

import os
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

BASE_DIR = Path(__file__).resolve().parent
SCREENSHOT_DIR = BASE_DIR / "screenshots"
SCREENSHOT_DIR.mkdir(exist_ok=True)


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run browser in headless mode.",
    )


@pytest.fixture(scope="session")
def driver(request: pytest.FixtureRequest):
    """Create and teardown Chrome WebDriver instance."""
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("--lang=ru")
    options.add_argument("--window-size=1920,1080")

    if request.config.getoption("--headless") or os.getenv("HEADLESS") == "1":
        options.add_argument("--headless=new")
        options.add_argument("--disable-gpu")

    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(10)

    yield browser

    browser.quit()


@pytest.fixture(autouse=True)
def screenshot_on_failure(request: pytest.FixtureRequest, driver):
    """Automatically save a screenshot if a test fails."""
    yield
    rep_call = getattr(request.node, "rep_call", None)
    if rep_call and rep_call.failed:
        screenshot_path = SCREENSHOT_DIR / f"FAIL_{request.node.name}.png"
        driver.save_screenshot(str(screenshot_path))


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item: pytest.Item, call):
    """Attach test report objects to node for use in fixtures."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
