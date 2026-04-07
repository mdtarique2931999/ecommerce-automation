from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select


class SearchPage:
    # Locators
    PRODUCT_LIST = (By.CLASS_NAME, "inventory_item")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    ADD_TO_CART_BTN = (By.CSS_SELECTOR, ".btn_inventory")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_all_products(self):
        return self.wait.until(EC.presence_of_all_elements_located(self.PRODUCT_LIST))

    def get_product_names(self):
        elements = self.driver.find_elements(*self.PRODUCT_NAMES)
        return [e.text for e in elements]

    def sort_products(self, sort_option):
        # Options: 'az', 'za', 'lohi', 'hilo'
        dropdown = Select(self.driver.find_element(*self.SORT_DROPDOWN))
        dropdown.select_by_value(sort_option)

    def add_first_product_to_cart(self):
        buttons = self.driver.find_elements(*self.ADD_TO_CART_BTN)
        if buttons:
            buttons[0].click()

    def get_cart_count(self):
        try:
            return int(self.driver.find_element(*self.CART_BADGE).text)
        except Exception:
            return 0

    def is_products_page_loaded(self):
        return "inventory" in self.driver.current_url
