from pages.base_page import BasePage
from appium.webdriver.common.appiumby import AppiumBy


class CountrySelectionPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.countryName = "Saudi Arabia"
        self.continueButton = "Continue"

    def select_country(self, country_name):
        self.click(AppiumBy.ACCESSIBILITY_ID, self.countryName)
    
    def click_continue(self):
        self.click(AppiumBy.ACCESSIBILITY_ID, self.continueButton)
