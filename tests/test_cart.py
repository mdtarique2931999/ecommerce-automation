import pytest
from pages.login_page import LoginPage
from pages.search_page import SearchPage
from pages.cart_page import CartPage


@pytest.fixture(autouse=True)
def login_and_add_product(driver):
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")
    search = SearchPage(driver)
    search.add_first_product_to_cart()


class TestCart:

    def test_cart_page_loaded(self, driver):
        cart = CartPage(driver)
        cart.go_to_cart()
        assert cart.is_cart_page_loaded(), "Cart page not loaded"

    def test_cart_has_one_item(self, driver):
        cart = CartPage(driver)
        cart.go_to_cart()
        assert cart.get_cart_item_count() == 1, "Cart item count mismatch"

    def test_cart_item_name_not_empty(self, driver):
        cart = CartPage(driver)
        cart.go_to_cart()
        names = cart.get_cart_item_names()
        assert len(names) > 0 and names[0] != "", "Cart item name is empty"

    def test_remove_item_from_cart(self, driver):
        cart = CartPage(driver)
        cart.go_to_cart()
        cart.remove_first_item()
        assert cart.get_cart_item_count() == 0, "Item not removed from cart"

    def test_checkout_button_navigates(self, driver):
        cart = CartPage(driver)
        cart.go_to_cart()
        cart.click_checkout()
        assert "checkout-step-one" in driver.current_url, "Checkout page not loaded"
