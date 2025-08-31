from pages.base_page import BasePage
from appium.webdriver.common.appiumby import AppiumBy
import logging

logger = logging.getLogger(__name__)

class HomePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # Example locators (update as needed)
        self.account_tab_bar = "//android.view.View[@content-desc='Account']"
        self.explore_tab_bar = "//android.view.View[@content-desc='Explore']"
        self.search_bar = "//android.widget.EditText[@text='Search Mumzworld']"
        self.products_list = "//android.view.ViewGroup[contains(@content-desc,'diaper')]"
        self.searched_product = "//com.horcrux.svg.SvgView[@resource-id='phosphor-react-native-plus-bold']//parent::android.view.ViewGroup/parent::android.view.ViewGroup"
    


    def tap_on_account(self):
        self.click(AppiumBy.XPATH, self.account_tab_bar)

    def search_product(self, productName):
        self.click(AppiumBy.XPATH, self.search_bar)
        import time
        time.sleep(1)  # Wait for keyboard/UI to be ready
        # Check if search bar is enabled and focusable
        search_bar_element = self.find_element(AppiumBy.XPATH, self.search_bar)
        is_enabled = search_bar_element.is_enabled()
        is_focusable = search_bar_element.get_attribute("focusable") == "true"
        if is_enabled and is_focusable:
            self.send_keys(AppiumBy.XPATH, self.search_bar, productName)
            #self.press_enter(AppiumBy.XPATH, self.search_bar)
        else:
            logger.warning(f"Search bar not enabled or not focusable. Skipping send_keys.")

    def select_product(self, index=1):
        self.select_element_by_index(AppiumBy.XPATH, self.products_list, index)

    def tap_on_product(self, index=0):
        self.select_element_by_index(AppiumBy.XPATH, self.searched_product, index)

    def tap_on_explore(self):
        self.click(AppiumBy.XPATH, self.explore_tab_bar)
