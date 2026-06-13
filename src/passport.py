"""Passport form filling and management module."""

import time

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from src.config import LONG_WAIT, SHORT_WAIT


def open_passport_form(driver: WebDriver) -> None:
    """Open the passport document form.

    Args:
        driver: Selenium WebDriver instance.
    """
    driver.maximize_window()
    driver.find_element(
        By.CSS_SELECTOR,
        ".form:nth-child(2) .document-tile:nth-child(1) > .document-name",
    ).click()


def fill_personal_info(
    driver: WebDriver,
    surname: str,
    name: str,
    patronymic: str,
    birthday: str,
) -> None:
    """Fill in personal information fields in the passport form.

    Args:
        driver: Selenium WebDriver instance.
        surname: Last name.
        name: First name.
        patronymic: Patronymic name.
        birthday: Date of birth in DD.MM.YYYY format.
    """
    driver.find_element(By.ID, "surname").send_keys(surname)
    driver.find_element(By.ID, "name").send_keys(name)
    driver.find_element(By.ID, "patronymic").send_keys(patronymic)

    birthday_input = driver.find_element(By.XPATH, '//*[@id="birthday"]/div/input')
    birthday_input.send_keys(birthday)
    driver.find_element(
        By.XPATH,
        "/html/body/div[2]/div/div/div/div[2]/table/tbody/tr[3]/td[5]",
    ).click()
    time.sleep(SHORT_WAIT)


def fill_passport_details(
    driver: WebDriver,
    series: str,
    number: str,
    date_of_issue: str,
    code: str,
    card_id: str,
    issued_by: str,
) -> None:
    """Fill in passport document details.

    Args:
        driver: Selenium WebDriver instance.
        series: Passport series (4 digits).
        number: Passport number (6 digits).
        date_of_issue: Date of issue in DD.MM.YYYY format.
        code: Department code (6 digits).
        card_id: Card ID number.
        issued_by: Issuing authority.
    """
    series_field = driver.find_element(By.ID, "passportSeries")
    series_field.clear()
    series_field.send_keys(series)

    number_field = driver.find_element(By.ID, "passportNumber")
    number_field.clear()
    number_field.send_keys(number)

    driver.find_element(By.XPATH, '//*[@id="dateOfIssue"]/div/input').send_keys(
        date_of_issue
    )

    code_field = driver.find_element(By.ID, "code")
    code_field.send_keys(Keys.CONTROL + "a")
    code_field.send_keys(Keys.DELETE)
    code_field.send_keys(code)

    card_field = driver.find_element(By.ID, "cardId")
    card_field.clear()
    card_field.send_keys(card_id)

    driver.find_element(By.ID, "issued").send_keys(issued_by)


def fill_contact_info(driver: WebDriver, phone: str, address: str) -> None:
    """Fill in contact information (phone and address).

    Args:
        driver: Selenium WebDriver instance.
        phone: Phone number (10 digits, without country code).
        address: Full address string.
    """
    phone_field = driver.find_element(By.ID, "phone")
    phone_field.send_keys(Keys.CONTROL + "a")
    phone_field.send_keys(Keys.DELETE)
    phone_field.send_keys(phone)

    address_input = driver.find_element(
        By.CSS_SELECTOR, "#address > div > div > input"
    )
    address_input.send_keys(Keys.CONTROL + "a")
    address_input.send_keys(Keys.DELETE)
    time.sleep(SHORT_WAIT)

    address_field = driver.find_element(By.XPATH, "//*[@id='address']/div/div/input")
    address_field.send_keys(address)
    address_field.click()

    wait = WebDriverWait(driver, 2)
    wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "vue-dadata__suggestions"))
    )
    address_field.send_keys(Keys.ARROW_DOWN)
    address_field.send_keys(Keys.ENTER)
    time.sleep(4)


def attach_passport_file(driver: WebDriver, file_path: str) -> None:
    """Attach a passport scan file.

    Args:
        driver: Selenium WebDriver instance.
        file_path: Absolute path to the file to upload.
    """
    upload_input = driver.find_element(
        By.CSS_SELECTOR,
        "#__layout > div > div.content-wrapper > div > div > "
        "div.content-page > div > div > div.form.passport-form.document-form > "
        "div.body > div.upload-widget.upload-widget > input[type=file]",
    )
    upload_input.send_keys(file_path)
    time.sleep(LONG_WAIT)


def submit_passport_form(driver: WebDriver) -> None:
    """Submit the passport form by clicking the save button.

    Args:
        driver: Selenium WebDriver instance.
    """
    driver.find_element(
        By.XPATH,
        "//div[@id='__layout']/div/div[3]/div/div/div[3]/"
        "div/div/div[2]/div[3]/div[9]/button[2]",
    ).click()
