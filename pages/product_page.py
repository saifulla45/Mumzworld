from pages.base_page import BasePage
from appium.webdriver.common.appiumby import AppiumBy
import time




class ProductPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.add_to_cart_button = "//android.widget.TextView[@text='Add to Cart']/parent::android.view.ViewGroup"
        self.item_added_text = "//android.widget.TextView[@text='Item added to cart']"
        self.item_name = "//android.widget.TextView[@text='Item added to cart']/following-sibling::android.widget.TextView"
        self.view_cart_button = "//android.widget.Button[@content-desc='View cart']"

    def add_to_cart(self):
        self.click(AppiumBy.XPATH, self.add_to_cart_button)

    def verify_item_added(self):
        return self.find_element(AppiumBy.XPATH, self.item_added_text)

    def tap_on_view_cart(self):
        time.sleep(2)
        self.wait_for_element(AppiumBy.XPATH, self.view_cart_button)
        self.click(AppiumBy.XPATH, self.view_cart_button)

    def get_item_name(self):
        return self.find_element(AppiumBy.XPATH, self.item_name).text
