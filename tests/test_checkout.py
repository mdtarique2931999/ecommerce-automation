import pytest
import csv
import os
from pages.login_page import LoginPage
from pages.search_page import SearchPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def get_checkout_data():
    data = []
    csv_path = os.path.join(os.path.dirname(__file__), "../test_data/checkout_data.csv")
    with open(csv_path, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            data.append((row["first_name"], row["last_name"], row["postal_code"], row["expected"]))
    return data


@pytest.fixture(autouse=True)
def login_and_go_to_checkout(driver):
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")
    search = SearchPage(driver)
    search.add_first_product_to_cart()
    cart = CartPage(driver)
    cart.go_to_cart()
    cart.click_checkout()


class TestCheckout:

    def test_checkout_page_loaded(self, driver):
        assert "checkout-step-one" in driver.current_url

    def test_valid_checkout(self, driver):
        checkout = CheckoutPage(driver)
        checkout.fill_checkout_info("John", "Doe", "560001")
        checkout.click_continue()
        checkout.click_finish()
        assert checkout.is_order_complete(), "Order not completed"

    def test_empty_first_name(self, driver):
        checkout = CheckoutPage(driver)
        checkout.fill_checkout_info("", "Doe", "560001")
        checkout.click_continue()
        error = checkout.get_error_message()
        assert "First Name is required" in error

    def test_empty_last_name(self, driver):
        checkout = CheckoutPage(driver)
        checkout.fill_checkout_info("John", "", "560001")
        checkout.click_continue()
        error = checkout.get_error_message()
        assert "Last Name is required" in error

    def test_empty_postal_code(self, driver):
        checkout = CheckoutPage(driver)
        checkout.fill_checkout_info("John", "Doe", "")
        checkout.click_continue()
        error = checkout.get_error_message()
        assert "Postal Code is required" in error

    def test_order_total_displayed(self, driver):
        checkout = CheckoutPage(driver)
        checkout.fill_checkout_info("John", "Doe", "560001")
        checkout.click_continue()
        total = checkout.get_order_total()
        assert "Total" in total, "Order total not displayed"

    @pytest.mark.parametrize("first_name,last_name,postal_code,expected", get_checkout_data())
    def test_checkout_data_driven(self, driver, first_name, last_name, postal_code, expected):
        checkout = CheckoutPage(driver)
        checkout.fill_checkout_info(first_name, last_name, postal_code)
        checkout.click_continue()
        if expected == "pass":
            checkout.click_finish()
            assert checkout.is_order_complete()
        else:
            error = checkout.get_error_message()
            assert error != ""
