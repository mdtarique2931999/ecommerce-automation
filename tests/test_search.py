import pytest
from pages.login_page import LoginPage
from pages.search_page import SearchPage


@pytest.fixture(autouse=True)
def login_first(driver):
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")


class TestSearch:

    def test_products_page_loaded(self, driver):
        search = SearchPage(driver)
        assert search.is_products_page_loaded(), "Products page not loaded"

    def test_products_are_displayed(self, driver):
        search = SearchPage(driver)
        products = search.get_all_products()
        assert len(products) > 0, "No products displayed on page"

    def test_product_names_not_empty(self, driver):
        search = SearchPage(driver)
        names = search.get_product_names()
        for name in names:
            assert name != "", "Product name is empty"

    def test_sort_by_name_az(self, driver):
        search = SearchPage(driver)
        search.sort_products("az")
        names = search.get_product_names()
        assert names == sorted(names), "Products not sorted A to Z"

    def test_sort_by_name_za(self, driver):
        search = SearchPage(driver)
        search.sort_products("za")
        names = search.get_product_names()
        assert names == sorted(names, reverse=True), "Products not sorted Z to A"

    def test_add_product_to_cart(self, driver):
        search = SearchPage(driver)
        search.add_first_product_to_cart()
        assert search.get_cart_count() == 1, "Product not added to cart"
