
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utils.config import logger
from selenium.webdriver.common.keys import Keys


class BasePage:
    def __init__(self, driver, timeout=40):
        self.driver = driver
        self.timeout = timeout

    def find_element(self, by, value):
        return WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located((by, value))
        )

    def find_elements(self, by, value):
        logger.info(f"Finding elements by {by} with value '{value}' and waiting for visibility")
        elements = WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_all_elements_located((by, value))
        )
        return elements

    def select_element_by_index(self, by, value, index=0):
        logger.info(f"Selecting element by {by} with value '{value}' at index {index}")
        elements = self.find_elements(by, value)
        for ele in elements:
            if ele == elements[index]:
                ele.click()
                return
        logger.warning(f"No element found at index {index}!")
        raise Exception(f"No element found at index {index}!")

    """def click(self, by, value):
        logger.info(f"Clicking element by {by} with value '{value}' (using TouchAction)")
        element = WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located((by, value))
        )
        try:
            action = TouchAction(self.driver)
            action.tap(element).perform()
        except Exception as e:
            logger.warning(f"TouchAction tap failed, falling back to element.click(): {e}")
            element.click()"""
    
    def click(self, by, value):
        logger.info(f"Clicking element by {by} with value '{value}' (using W3C Actions)")
        element = WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located((by, value))
        )
        try:
            # Use W3C Actions API for tap
            actions = self.driver.create_action_chain()
            actions.pointer_action.move_to(element).pointer_action.down().pointer_action.up()
            actions.perform()
        except Exception as e:
            logger.warning(f"W3C Actions tap failed, falling back to element.click(): {e}")
            element.click()
            logger.info(f"Clicked element by {by} with value '{value}' using element.click()")

    def send_keys(self, by, value, text):
        logger.info(f"Sending keys '{text}' to element by {by} with value '{value}'")
        element = self.find_element(by, value)
        element.clear()
        element.send_keys(text)
        logger.info(f"Entered'{text}' to element by {by} with value '{value}'")

    def press_enter(self, by, value):
        logger.info(f"Pressing ENTER on element by {by} with value '{value}'")
        element = self.find_element(by, value)
        element.send_keys(Keys.ENTER)
        logger.info(f"Pressed ENTER on element by {by} with value '{value}'")

    def is_element_displayed(self, by, value):
        logger.info(f"Checking if element by {by} with value '{value}' is displayed")
        try:
            elements = self.find_elements(by, value)
            return any(ele.is_displayed() for ele in elements)
        except Exception as e:
            logger.warning(f"Element not found or not displayed: {e}")
            return False

    def wait_for_element(self, by, value):
        logger.info(f"Waiting for element by {by} with value '{value}' to be visible")
        try:
            element = WebDriverWait(self.driver, self.timeout).until(
                EC.visibility_of_element_located((by, value))
            )
            logger.info(f"Element found by {by} with value '{value}'")
            return element
        except TimeoutException:
            logger.warning(f"Element not found by {by} with value '{value}' within timeout")
            return None
