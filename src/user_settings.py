"""User settings and profile management module."""

import time

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver

from src.config import BASE_URL, CABINET_SECURITY_PATH, LONG_WAIT, MEDIUM_WAIT


def navigate_to_security_settings(driver: WebDriver) -> None:
    """Navigate to the security settings page.

    Args:
        driver: Selenium WebDriver instance.
    """
    driver.get(f"{BASE_URL}{CABINET_SECURITY_PATH}")
    time.sleep(LONG_WAIT)


def change_phone_number(driver: WebDriver, new_phone: str) -> None:
    """Change the user's phone number in security settings.

    Args:
        driver: Selenium WebDriver instance.
        new_phone: New phone number (10 digits).
    """
    phone_section_xpath = (
        "/html/body/div/div/div/div[3]/div/div/div[2]/div/div/div/div[2]/div[1]/div[1]"
    )
    driver.find_element(By.XPATH, phone_section_xpath).click()
    time.sleep(MEDIUM_WAIT)

    phone_input_xpath = (
        "//*[@id='__layout']/div/div[3]/div/div/div[2]/"
        "div/div/div/div[2]/form/div/div/input"
    )
    phone_input = driver.find_element(By.XPATH, phone_input_xpath)
    phone_input.click()
    phone_input.send_keys(Keys.CONTROL + "a")
    phone_input.send_keys(Keys.DELETE)
    phone_input.send_keys(new_phone)

    submit_xpath = (
        "//*[@id='__layout']/div/div[3]/div/div/div[2]/"
        "div/div/div/div[2]/form/button"
    )
    driver.find_element(By.XPATH, submit_xpath).click()
    time.sleep(MEDIUM_WAIT)
