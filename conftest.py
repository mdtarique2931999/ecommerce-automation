import pytest
from utils.driver_setup import get_driver


@pytest.fixture(scope="function")
def driver():
    driver = get_driver()
    driver.get("https://www.saucedemo.com")  # Demo e-commerce site
    yield driver
    driver.quit()
