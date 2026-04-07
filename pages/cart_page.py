from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    # Locators
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    REMOVE_BUTTONS = (By.CSS_SELECTOR, ".cart_button")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def go_to_cart(self):
        self.driver.find_element(*self.CART_ICON).click()

    def get_cart_items(self):
        return self.driver.find_elements(*self.CART_ITEMS)

    def get_cart_item_names(self):
        elements = self.driver.find_elements(*self.ITEM_NAMES)
        return [e.text for e in elements]

    def get_cart_item_count(self):
        return len(self.get_cart_items())

    def remove_first_item(self):
        buttons = self.driver.find_elements(*self.REMOVE_BUTTONS)
        if buttons:
            buttons[0].click()

    def click_checkout(self):
        self.wait.until(EC.element_to_be_clickable(self.CHECKOUT_BUTTON)).click()

    def is_cart_page_loaded(self):
        return "cart" in self.driver.current_url
