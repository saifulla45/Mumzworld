from pages.base_page import BasePage
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import TimeoutException


class AccountPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.sign_button = "//android.widget.Button[@content-desc='Sign In']"
        self.profile_name = "//android.view.ViewGroup[contains(@content-desc,'SA')]"


    def tap_sign_in(self):
        self.click(AppiumBy.XPATH, self.sign_button)

    def get_profile_name(self):
        return self.get_text(AppiumBy.XPATH, self.profile_name)


    def is_profile_name_displayed(self):
        return self.is_element_displayed(AppiumBy.XPATH, self.profile_name)
