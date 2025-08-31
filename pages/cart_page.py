from pages.base_page import BasePage
from appium.webdriver.common.appiumby import AppiumBy
import time


class CartPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.cart_items = "//android.widget.TextView[@text='Remove']/parent::android.view.ViewGroup/parent::android.view.ViewGroup"
        self.checkout_button = "//android.widget.Button[@content-desc='Checkout']"
        self.cart_item_list = "(//com.horcrux.svg.SvgView/preceding-sibling::android.widget.TextView)[3]"

    def is_cart_item_displayed(self):
        return self.is_element_displayed(AppiumBy.XPATH, self.cart_items)

    def get_cart_item_name(self):
        return self.find_element(AppiumBy.XPATH, self.cart_item_list).text
