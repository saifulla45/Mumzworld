import pytest
import logging
from pages.cart_page import CartPage
from pages.home_page import HomePage
from pages.product_page import ProductPage
import base64

logger = logging.getLogger(__name__)

def test_add_to_cart(driver, select_country):
    logger.info("Starting add to cart test")
    home_page = HomePage(driver)
    product_page = ProductPage(driver)
    cart_page = CartPage(driver)
    home_page.tap_on_explore()
    logger.info("Tapped on Explore tab")
    home_page.search_product("diaper")
    logger.info(f"Searched for product: diaper")
    home_page.select_product()
    logger.info("Selected the first product from the list")
    home_page.tap_on_product()
    logger.info("Taped on the selected product")
    product_page.add_to_cart()
    logger.info("Tapped on Add To Cart button")
    assert product_page.verify_item_added().text == "Item added to cart", "Item was not added to cart"
    logger.info("Successfully verified item added to cart Text")
    expected_item_name = product_page.get_item_name()
    logger.info(f"Expected item name to verify in cart: {expected_item_name}")
    product_page.tap_on_view_cart()
    logger.info("Tapped on view cart button")
    assert cart_page.is_cart_item_displayed(), "Cart item is not correct"
    logger.info(f"Successfully verified item is displayed in the cart page")
    actual_item_name = cart_page.get_cart_item_name()
    logger.info(f"Actual item name in cart: {actual_item_name}")
    assert actual_item_name == expected_item_name, "Item name in cart does not match expected"
   
