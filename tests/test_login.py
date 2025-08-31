import pytest
from pages.home_page import HomePage
from pages.account_page import AccountPage
from pages.country_selection_page import CountrySelectionPage
from pages.login_page import LoginPage
from utils.config import logger

def test_login_to_account(driver, select_country):
    logger.info("Starting login to account test")
    home_page = HomePage(driver)
    account_page = AccountPage(driver)
    login_page = LoginPage(driver)
    logger.info("Navigating to account page")
    home_page.tap_on_account()
    logger.info("Tapping sign in on account page")
    account_page.tap_sign_in()
    logger.info("Logging in with provided credentials")
    login_page.login("saifulla.attar5227@gmail.com", "S@!f23755")
    logger.info("Asserting profile name element is displayed after login")
    assert account_page.is_profile_name_displayed(), "Profile name element is not displayed!"
