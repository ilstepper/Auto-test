import logging
import sys

from selenium import webdriver
from selenium.common.exceptions import (
    NoSuchElementException,
    TimeoutException,
    WebDriverException,
)
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger(__name__)

DEFAULT_TIMEOUT = 10


def wait_for(driver, by, value, timeout=DEFAULT_TIMEOUT):
    """Wait for an element to be present and return it, propagating TimeoutException."""
    return WebDriverWait(driver, timeout).until(
        EC.presence_of_element_located((by, value))
    )


def wait_and_click(driver, by, value, timeout=DEFAULT_TIMEOUT):
    """Wait for an element to be clickable, click it, and return it."""
    element = WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable((by, value))
    )
    element.click()
    return element


def wait_and_type(driver, by, value, text, timeout=DEFAULT_TIMEOUT, clear=False):
    """Wait for an element, optionally clear it, then type text."""
    element = wait_for(driver, by, value, timeout)
    if clear:
        element.clear()
    element.send_keys(text)
    return element


def clear_field_with_keys(driver, by, value, timeout=DEFAULT_TIMEOUT):
    """Select-all and delete field content via keyboard shortcuts."""
    element = wait_for(driver, by, value, timeout)
    element.send_keys(Keys.CONTROL + "a")
    element.send_keys(Keys.DELETE)
    return element


def login_as_student(driver):
    """Log in as the student user on qa.neapro.site."""
    logger.info("Logging in as student...")
    driver.get("https://qa.neapro.site/login")

    wait_and_click(driver, By.CSS_SELECTOR, ".fieldset:nth-child(1) input")
    wait_and_type(
        driver, By.CSS_SELECTOR, ".fieldset:nth-child(1) input",
        "viktorovich1977@gmail.com",
    )
    wait_and_type(
        driver, By.CSS_SELECTOR, ".fieldset:nth-child(2) input", "123456",
    )
    wait_and_click(driver, By.CSS_SELECTOR, ".btn")

    WebDriverWait(driver, DEFAULT_TIMEOUT).until(
        EC.url_changes("https://qa.neapro.site/login")
    )
    logger.info("Student login successful (URL changed to %s).", driver.current_url)


def fill_passport_form(driver):
    """Fill in the passport document form."""
    logger.info("Filling passport form...")
    driver.maximize_window()

    wait_and_click(
        driver, By.CSS_SELECTOR,
        ".form:nth-child(2) .document-tile:nth-child(1) > .document-name",
    )

    wait_and_type(driver, By.ID, "surname", "Семёнов")
    wait_and_type(driver, By.ID, "name", "Семён")
    wait_and_type(driver, By.ID, "patronymic", "Семёнович")

    wait_and_type(
        driver, By.XPATH, '//*[@id="birthday"]/div/input', "15.08.1982",
    )
    wait_and_click(
        driver, By.XPATH,
        "/html/body/div[2]/div/div/div/div[2]/table/tbody/tr[3]/td[5]",
    )

    wait_and_type(driver, By.ID, "passportSeries", "1234", clear=True)
    wait_and_type(driver, By.ID, "passportNumber", "567890", clear=True)
    wait_and_type(
        driver, By.XPATH, '//*[@id="dateOfIssue"]/div/input', "25.10.2005",
    )

    clear_field_with_keys(driver, By.ID, "code")
    wait_and_type(driver, By.ID, "code", "123456")

    wait_and_type(driver, By.ID, "cardId", "12345678910", clear=True)
    wait_and_type(driver, By.ID, "issued", "УВД г.Рыбинска")

    clear_field_with_keys(driver, By.ID, "phone")
    wait_and_type(driver, By.ID, "phone", "9991234567")

    address_selector = "#address > div > div > input"
    clear_field_with_keys(driver, By.CSS_SELECTOR, address_selector)

    address = wait_for(driver, By.XPATH, "//*[@id='address']/div/div/input")
    address.send_keys("г Рыбинск, ул 50 Лет Влксм, д 42")
    address.click()

    WebDriverWait(driver, DEFAULT_TIMEOUT).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "vue-dadata__suggestions"))
    )
    address.send_keys(Keys.ARROW_DOWN)
    address.send_keys(Keys.ENTER)

    logger.info("Passport form filled successfully.")


def attach_passport_file(driver):
    """Upload the passport scan and submit the form."""
    logger.info("Attaching passport file...")
    file_path = 'C:\\Users\\Иван\\Pictures\\1.jpg'

    file_input = wait_for(
        driver, By.CSS_SELECTOR,
        "#__layout > div > div.content-wrapper > div > div > div.content-page "
        "> div > div > div.form.passport-form.document-form > div.body "
        "> div.upload-widget.upload-widget > input[type=file]",
    )
    file_input.send_keys(file_path)

    wait_and_click(
        driver, By.XPATH,
        "//div[@id='__layout']/div/div[3]/div/div/div[3]"
        "/div/div/div[2]/div[3]/div[9]/button[2]",
        timeout=15,
    )
    logger.info("Passport file attached and form submitted.")


def approve_passport_in_admin(driver):
    """Log into the admin panel and approve the passport document."""
    logger.info("Approving passport in admin panel...")
    driver.get("https://adminqa.neapro.site/login")

    wait_and_type(driver, By.ID, "admin_email", " moderat@neapro.ru")
    wait_and_type(driver, By.ID, "admin_password", "Aa123456")
    wait_and_click(driver, By.NAME, "commit")

    WebDriverWait(driver, DEFAULT_TIMEOUT).until(
        EC.url_changes("https://adminqa.neapro.site/login")
    )
    logger.info("Admin login successful.")

    wait_and_click(driver, By.XPATH, "//*[@id='students']/a")
    wait_and_click(driver, By.XPATH, "//*[@id='documents']/a")

    driver.get(
        "https://adminqa.neapro.site/documents"
        "?q%5Buser_id_eq%5D=1993"
        "&commit=%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%82%D1%8C"
        "&order=id_desc"
    )

    wait_and_click(
        driver, By.XPATH,
        "/html/body/div/div[4]/div[1]/div/form/div[2]"
        "/div[1]/div/div/table/tbody/tr[1]/td[6]/div/div[1]",
    )

    search_input = wait_for(
        driver, By.XPATH, "/html/body/span/span/span[1]/input",
    )
    search_input.send_keys("Принят")
    search_input.send_keys(Keys.ENTER)

    logger.info("Passport approved.")


def change_phone_and_logout(driver):
    """Re-login as student, change phone number, then log out."""
    logger.info("Changing phone number and logging out...")
    login_as_student(driver)

    driver.get("https://qa.neapro.site/cabinet/setting")
    driver.get("https://qa.neapro.site/cabinet/security")

    phone_input_xpath = (
        "//*[@id='__layout']/div/div[3]/div/div/div[2]"
        "/div/div/div/div[2]/form/div/div/input"
    )

    wait_and_click(
        driver, By.XPATH,
        "/html/body/div/div/div/div[3]/div/div/div[2]"
        "/div/div/div/div[2]/div[1]/div[1]",
    )

    phone_field = wait_for(driver, By.XPATH, phone_input_xpath)
    phone_field.click()
    phone_field.send_keys(Keys.CONTROL + "a")
    phone_field.send_keys(Keys.DELETE)
    phone_field.send_keys("9996663311")

    wait_and_click(
        driver, By.XPATH,
        "//*[@id='__layout']/div/div[3]/div/div/div[2]"
        "/div/div/div/div[2]/form/button",
    )

    wait_and_click(
        driver, By.XPATH, ".//*[@id='__layout']/div/div[1]/div/div[2]",
    )

    wait_and_click(
        driver, By.XPATH,
        "//*[@id='__layout']/div/div[1]/div/div[1]/div[1]/div/div",
    )
    logger.info("Phone changed and logged out.")


def delete_passport_in_admin(driver):
    """Navigate to admin documents page and delete the passport entry."""
    logger.info("Deleting passport in admin panel...")
    driver.get(
        "https://adminqa.neapro.site/documents"
        "?q%5Buser_id_eq%5D=1993"
        "&commit=%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%82%D1%8C"
        "&order=id_desc"
    )

    wait_and_click(
        driver, By.XPATH,
        "/html/body/div/div[4]/div[1]/div/form/div[2]"
        "/div[1]/div/div/table/tbody/tr[1]/td[7]/div/a[3]",
    )

    try:
        WebDriverWait(driver, 5).until(EC.alert_is_present())
        driver.switch_to.alert.accept()
        logger.info("Passport deletion confirmed via alert.")
    except TimeoutException:
        logger.warning("No confirmation alert appeared after clicking delete.")

    logger.info("Passport deleted.")


def main():
    logger.info("Starting Bumbleby auto-test...")
    driver = None
    try:
        s = Service('C:/Test/chromedriver.exe')
        driver = webdriver.Chrome(service=s)
    except WebDriverException as exc:
        logger.error("Failed to start Chrome WebDriver: %s", exc)
        sys.exit(1)

    try:
        login_as_student(driver)
        fill_passport_form(driver)
        attach_passport_file(driver)
        approve_passport_in_admin(driver)
        change_phone_and_logout(driver)
        delete_passport_in_admin(driver)
        logger.info("All test steps completed successfully.")
    except TimeoutException as exc:
        logger.error("Timed out waiting for element: %s", exc)
        raise
    except NoSuchElementException as exc:
        logger.error("Element not found: %s", exc)
        raise
    except WebDriverException as exc:
        logger.error("WebDriver error: %s", exc)
        raise
    finally:
        if driver is not None:
            driver.quit()
            logger.info("Browser closed.")


if __name__ == "__main__":
    main()
