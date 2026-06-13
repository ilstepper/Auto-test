"""Shared utilities for Selenium-based test automation."""

import time

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def login_student(driver: WebDriver, email: str, password: str) -> None:
    """Log in to the student portal at qa.neapro.site."""
    driver.get("https://qa.neapro.site/login")
    email_input = driver.find_element(By.CSS_SELECTOR, ".fieldset:nth-child(1) input")
    email_input.click()
    email_input.send_keys(email)
    driver.find_element(By.CSS_SELECTOR, ".fieldset:nth-child(2) input").send_keys(
        password
    )
    driver.find_element(By.CSS_SELECTOR, ".btn").click()
    time.sleep(3)


def login_admin(driver: WebDriver, email: str, password: str) -> None:
    """Log in to the admin panel at adminqa.neapro.site."""
    driver.get("https://adminqa.neapro.site/login")
    driver.find_element(By.ID, "admin_email").send_keys(email)
    driver.find_element(By.ID, "admin_password").send_keys(password)
    driver.find_element(By.NAME, "commit").click()


def clear_and_type(element: WebElement, text: str) -> None:
    """Select all text in an element, delete it, then type new text."""
    element.send_keys(Keys.CONTROL + "a")
    element.send_keys(Keys.DELETE)
    element.send_keys(text)


def clear_and_type_by_id(driver: WebDriver, element_id: str, text: str) -> None:
    """Find an element by ID, clear it, and type new text."""
    element = driver.find_element(By.ID, element_id)
    clear_and_type(element, text)


def wait_and_click(driver: WebDriver, locator: tuple, timeout: int = 10) -> WebElement:
    """Wait for an element to be clickable, then click it."""
    wait = WebDriverWait(driver, timeout)
    element = wait.until(EC.element_to_be_clickable(locator))
    element.click()
    return element


def wait_for_visible(
    driver: WebDriver, locator: tuple, timeout: int = 10
) -> WebElement:
    """Wait for an element to be visible and return it."""
    wait = WebDriverWait(driver, timeout)
    return wait.until(EC.visibility_of_element_located(locator))


def fill_address_with_suggestion(
    driver: WebDriver, address_text: str, timeout: int = 2
) -> None:
    """Type an address into the dadata field and select the first suggestion."""
    address_input = driver.find_element(By.XPATH, "//*[@id='address']/div/div/input")
    clear_and_type(address_input, address_text)
    address_input.click()
    wait = WebDriverWait(driver, timeout)
    wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "vue-dadata__suggestions"))
    )
    address_input.send_keys(Keys.ARROW_DOWN)
    address_input.send_keys(Keys.ENTER)
    time.sleep(4)
