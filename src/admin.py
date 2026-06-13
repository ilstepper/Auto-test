"""Admin panel operations module."""

import time

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver

from src.config import ADMIN_URL, SHORT_WAIT


def navigate_to_documents(driver: WebDriver) -> None:
    """Navigate to the documents section in admin panel.

    Args:
        driver: Selenium WebDriver instance.
    """
    driver.find_element(By.XPATH, "//*[@id='students']/a").click()
    driver.find_element(By.XPATH, "//*[@id='documents']/a").click()


def filter_documents_by_user(driver: WebDriver, user_id: int) -> None:
    """Filter documents by user ID.

    Args:
        driver: Selenium WebDriver instance.
        user_id: The user ID to filter by.
    """
    url = (
        f"{ADMIN_URL}/documents?"
        f"q%5Buser_id_eq%5D={user_id}&"
        "commit=%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%82%D1%8C&"
        "order=id_desc"
    )
    driver.get(url)


def approve_document(driver: WebDriver, status_text: str = "Принят") -> None:
    """Approve a document by setting its status.

    Args:
        driver: Selenium WebDriver instance.
        status_text: The status to set (default: "Принят" / Accepted).
    """
    driver.find_element(
        By.XPATH,
        "/html/body/div/div[4]/div[1]/div/form/div[2]/div[1]/"
        "div/div/table/tbody/tr[1]/td[6]/div/div[1]",
    ).click()
    time.sleep(SHORT_WAIT)

    status_input = driver.find_element(
        By.XPATH, "/html/body/span/span/span[1]/input"
    )
    status_input.send_keys(status_text)
    status_input.send_keys(Keys.ENTER)


def delete_document(driver: WebDriver) -> None:
    """Delete the first document in the list.

    Args:
        driver: Selenium WebDriver instance.
    """
    driver.find_element(
        By.XPATH,
        "/html/body/div/div[4]/div[1]/div/form/div[2]/div[1]/"
        "div/div/table/tbody/tr[1]/td[7]/div/a[3]",
    ).click()
    driver.switch_to.alert.accept()
