import pytest
from pages.login_page import LoginPage


class TestLogin:

    def test_valid_login(self, driver):
        login = LoginPage(driver)
        login.login("standard_user", "secret_sauce")
        assert login.is_login_successful(), "Login failed with valid credentials"

    def test_invalid_password(self, driver):
        login = LoginPage(driver)
        login.login("standard_user", "wrong_password")
        error = login.get_error_message()
        assert "Username and password do not match" in error

    def test_empty_username(self, driver):
        login = LoginPage(driver)
        login.login("", "secret_sauce")
        error = login.get_error_message()
        assert "Username is required" in error

    def test_empty_password(self, driver):
        login = LoginPage(driver)
        login.login("standard_user", "")
        error = login.get_error_message()
        assert "Password is required" in error

    def test_locked_out_user(self, driver):
        login = LoginPage(driver)
        login.login("locked_out_user", "secret_sauce")
        error = login.get_error_message()
        assert "locked out" in error.lower()

    @pytest.mark.parametrize("username, password, expected", [
        ("standard_user", "secret_sauce", True),
        ("wrong_user", "secret_sauce", False),
        ("standard_user", "wrong_pass", False),
        ("", "", False),
    ])
    def test_login_data_driven(self, driver, username, password, expected):
        login = LoginPage(driver)
        login.login(username, password)
        assert login.is_login_successful() == expected
