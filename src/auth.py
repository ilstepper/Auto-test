"""Authentication module for login/logout operations."""

import time

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from src.config import BASE_URL, LOGIN_PATH, MEDIUM_WAIT


def login_user(driver: WebDriver, email: str, password: str) -> None:
    """Log in a user on the QA site.

    Args:
        driver: Selenium WebDriver instance.
        email: User email address.
        password: User password.
    """
    driver.get(f"{BASE_URL}{LOGIN_PATH}")
    email_field = driver.find_element(By.CSS_SELECTOR, ".fieldset:nth-child(1) input")
    email_field.click()
    email_field.send_keys(email)
    password_field = driver.find_element(By.CSS_SELECTOR, ".fieldset:nth-child(2) input")
    password_field.send_keys(password)
    driver.find_element(By.CSS_SELECTOR, ".btn").click()
    time.sleep(MEDIUM_WAIT)


def login_admin(driver: WebDriver, email: str, password: str) -> None:
    """Log in to the admin panel.

    Args:
        driver: Selenium WebDriver instance.
        email: Admin email address.
        password: Admin password.
    """
    from src.config import ADMIN_URL

    driver.get(f"{ADMIN_URL}{LOGIN_PATH}")
    driver.find_element(By.ID, "admin_email").send_keys(email)
    driver.find_element(By.ID, "admin_password").send_keys(password)
    driver.find_element(By.NAME, "commit").click()


def logout_user(driver: WebDriver) -> None:
    """Log out the current user by clicking the profile menu and logout button.

    Args:
        driver: Selenium WebDriver instance.
    """
    time.sleep(MEDIUM_WAIT)
    driver.find_element(
        By.XPATH, ".//*[@id='__layout']/div/div[1]/div/div[2]"
    ).click()
    time.sleep(MEDIUM_WAIT)
    driver.find_element(
        By.XPATH, "//*[@id='__layout']/div/div[1]/div/div[1]/div[1]/div/div"
    ).click()
