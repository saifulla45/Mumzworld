from pages.base_page import BasePage
from appium.webdriver.common.appiumby import AppiumBy
import logging

logger = logging.getLogger(__name__)


class LoginPage(BasePage):
    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)
        self.email_field = "//android.widget.EditText[@text='Email']"
        self.password_field = "//android.widget.EditText[@text='Password']"
        self.sign_in_button = "//android.view.ViewGroup[@content-desc='auth-primary-action']"

    def enter_email(self, email):
        self.send_keys(AppiumBy.XPATH, self.email_field, email)

    def enter_password(self, password):
        self.send_keys(AppiumBy.XPATH, self.password_field, password)

    def tap_sign_in_button(self):
        self.click(AppiumBy.XPATH, self.sign_in_button)

    def login(self, email, password):
        self.enter_email(email)
        logger.info(f"Entered email address")
        self.enter_password(password)
        logger.info(f"Entered password")
        self.tap_sign_in_button()
        logger.info(f"Tapped sign in button")
    
