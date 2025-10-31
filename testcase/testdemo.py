import pytest


@pytest.skip
def test_demo1(driver):
    driver.get("https://bing.com")
