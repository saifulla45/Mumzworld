import pytest
import logging
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions
from utils.config import logger
from utils import config
from pages.country_selection_page import CountrySelectionPage


logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

def pytest_addoption(parser):
    parser.addoption("--platform", action="store", default="android", help="Platform to run tests: android or ios")
    parser.addoption("--deviceName", action="store", default=None, help="Device name (overrides config)")


@pytest.fixture(scope="session")
def driver(request):
    platform = request.config.getoption("platform").lower()
    caps = config.desired_caps.get(platform, {}).copy()
    deviceName = request.config.getoption("deviceName")
    if deviceName:
        caps["deviceName"] = deviceName

    if platform == "android":
        options = UiAutomator2Options()
        for key, value in caps.items():
            options.set_capability(key, value)
    elif platform == "ios":
        options = XCUITestOptions()
        for key, value in caps.items():
            options.set_capability(key, value)
    else:
        raise ValueError(f"Unsupported platform: {platform}")

    driver = webdriver.Remote("http://localhost:4723", options=options)
    yield driver
    driver.quit()

@pytest.fixture(scope="session")
def select_country(driver):
    logger.info("Selecting country: Saudi Arabia")
    country_selection = CountrySelectionPage(driver)
    country_selection.select_country("Saudi Arabia")
    logger.info("Clicking continue after country selection")
    country_selection.click_continue()

