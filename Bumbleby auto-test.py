import os
import time

from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

load_dotenv()

QA_USER_EMAIL = os.environ["QA_USER_EMAIL"]
QA_USER_PASSWORD = os.environ["QA_USER_PASSWORD"]
QA_ADMIN_EMAIL = os.environ["QA_ADMIN_EMAIL"]
QA_ADMIN_PASSWORD = os.environ["QA_ADMIN_PASSWORD"]

CHROMEDRIVER_PATH = os.environ.get("CHROMEDRIVER_PATH", "")
UPLOAD_FILE_PATH = os.environ.get("UPLOAD_FILE_PATH", "")

TEST_SURNAME = os.environ.get("TEST_SURNAME", "")
TEST_NAME = os.environ.get("TEST_NAME", "")
TEST_PATRONYMIC = os.environ.get("TEST_PATRONYMIC", "")
TEST_BIRTHDAY = os.environ.get("TEST_BIRTHDAY", "15.08.1982")
TEST_PASSPORT_SERIES = os.environ.get("TEST_PASSPORT_SERIES", "0000")
TEST_PASSPORT_NUMBER = os.environ.get("TEST_PASSPORT_NUMBER", "000000")
TEST_DATE_OF_ISSUE = os.environ.get("TEST_DATE_OF_ISSUE", "25.10.2005")
TEST_DEPARTMENT_CODE = os.environ.get("TEST_DEPARTMENT_CODE", "000000")
TEST_CARD_ID = os.environ.get("TEST_CARD_ID", "00000000000")
TEST_ISSUED_BY = os.environ.get("TEST_ISSUED_BY", "")
TEST_PHONE = os.environ.get("TEST_PHONE", "9990000000")
TEST_ADDRESS = os.environ.get("TEST_ADDRESS", "")
TEST_NEW_PHONE = os.environ.get("TEST_NEW_PHONE", "9990000001")

if CHROMEDRIVER_PATH:
    s = Service(CHROMEDRIVER_PATH)
    driver = webdriver.Chrome(service=s)
else:
    driver = webdriver.Chrome()


# Login as student
driver.get("https://qa.neapro.site/login")
driver.find_element(By.CSS_SELECTOR, ".fieldset:nth-child(1) input").click()
driver.find_element(By.CSS_SELECTOR, ".fieldset:nth-child(1) input").send_keys(QA_USER_EMAIL)
driver.find_element(By.CSS_SELECTOR, ".fieldset:nth-child(2) input").send_keys(QA_USER_PASSWORD)
driver.find_element(By.CSS_SELECTOR, ".btn").click()
time.sleep(3)

# Fill passport form
driver.maximize_window()
driver.find_element(By.CSS_SELECTOR, ".form:nth-child(2) .document-tile:nth-child(1) > .document-name").click()
driver.find_element(By.ID, "surname").send_keys(TEST_SURNAME)
driver.find_element(By.ID, "name").send_keys(TEST_NAME)
driver.find_element(By.ID, "patronymic").send_keys(TEST_PATRONYMIC)

driver.find_element(By.XPATH, '//*[@id="birthday"]/div/input').send_keys(TEST_BIRTHDAY)
driver.find_element(By.XPATH, "/html/body/div[2]/div/div/div/div[2]/table/tbody/tr[3]/td[5]").click()
time.sleep(1)

driver.find_element(By.ID, 'passportSeries').clear()
driver.find_element(By.ID, 'passportSeries').send_keys(TEST_PASSPORT_SERIES)
driver.find_element(By.ID, 'passportNumber').clear()
driver.find_element(By.ID, 'passportNumber').send_keys(TEST_PASSPORT_NUMBER)

driver.find_element(By.XPATH, '//*[@id="dateOfIssue"]/div/input').send_keys(TEST_DATE_OF_ISSUE)

driver.find_element(By.ID, 'code').send_keys(Keys.CONTROL + "a")
driver.find_element(By.ID, 'code').send_keys(Keys.DELETE)
driver.find_element(By.ID, 'code').send_keys(TEST_DEPARTMENT_CODE)
driver.find_element(By.ID, 'cardId').clear()
driver.find_element(By.ID, 'cardId').send_keys(TEST_CARD_ID)

driver.find_element(By.ID, 'issued').send_keys(TEST_ISSUED_BY)

driver.find_element(By.ID, 'phone').send_keys(Keys.CONTROL + "a")
driver.find_element(By.ID, 'phone').send_keys(Keys.DELETE)
driver.find_element(By.ID, 'phone').send_keys(TEST_PHONE)

driver.find_element(By.CSS_SELECTOR, "#address > div > div > input").send_keys(Keys.CONTROL + "a")
driver.find_element(By.CSS_SELECTOR, "#address > div > div > input").send_keys(Keys.DELETE)
time.sleep(1)

address = driver.find_element(By.XPATH, "//*[@id='address']/div/div/input")
address.send_keys(TEST_ADDRESS)
address.click()
wait = WebDriverWait(driver, 2)
wait.until(EC.visibility_of_element_located((By.CLASS_NAME, 'vue-dadata__suggestions')))
address.send_keys(Keys.ARROW_DOWN)
address.send_keys(Keys.ENTER)
time.sleep(4)

# Attach passport file
driver.find_element(By.CSS_SELECTOR, '#__layout > div > div.content-wrapper > div > div > div.content-page > div > div > div.form.passport-form.document-form > div.body > div.upload-widget.upload-widget > input[type=file]').send_keys(UPLOAD_FILE_PATH)
time.sleep(5)
driver.find_element(By.XPATH, "//div[@id='__layout']/div/div[3]/div/div/div[3]/div/div/div[2]/div[3]/div[9]/button[2]").click()

# Approve passport in admin panel
driver.get("https://adminqa.neapro.site/login")
driver.find_element(By.ID, "admin_email").send_keys(QA_ADMIN_EMAIL)
driver.find_element(By.ID, "admin_password").send_keys(QA_ADMIN_PASSWORD)
driver.find_element(By.NAME, "commit").click()

driver.find_element(By.XPATH, "//*[@id='students']/a").click()
driver.find_element(By.XPATH, "//*[@id='documents']/a").click()
driver.get("https://adminqa.neapro.site/documents?q%5Buser_id_eq%5D=1993&commit=%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%82%D1%8C&order=id_desc")
driver.find_element(By.XPATH, "/html/body/div/div[4]/div[1]/div/form/div[2]/div[1]/div/div/table/tbody/tr[1]/td[6]/div/div[1]").click()
time.sleep(1)
driver.find_element(By.XPATH, "/html/body/span/span/span[1]/input").send_keys("\u041f\u0440\u0438\u043d\u044f\u0442")
driver.find_element(By.XPATH, "/html/body/span/span/span[1]/input").send_keys(Keys.ENTER)

# Re-login as student, change phone, logout
driver.get("https://qa.neapro.site/login")
driver.find_element(By.CSS_SELECTOR, ".fieldset:nth-child(1) input").click()
driver.find_element(By.CSS_SELECTOR, ".fieldset:nth-child(1) input").send_keys(QA_USER_EMAIL)
driver.find_element(By.CSS_SELECTOR, ".fieldset:nth-child(2) input").send_keys(QA_USER_PASSWORD)
driver.find_element(By.CSS_SELECTOR, ".btn").click()
time.sleep(3)
driver.get("https://qa.neapro.site/cabinet/setting")
driver.get("https://qa.neapro.site/cabinet/security")
time.sleep(5)
driver.find_element(By.XPATH, "/html/body/div/div/div/div[3]/div/div/div[2]/div/div/div/div[2]/div[1]/div[1]").click()
time.sleep(3)
driver.find_element(By.XPATH, "//*[@id='__layout']/div/div[3]/div/div/div[2]/div/div/div/div[2]/form/div/div/input").click()
driver.find_element(By.XPATH, "//*[@id='__layout']/div/div[3]/div/div/div[2]/div/div/div/div[2]/form/div/div/input").send_keys(Keys.CONTROL + "a")
driver.find_element(By.XPATH, "//*[@id='__layout']/div/div[3]/div/div/div[2]/div/div/div/div[2]/form/div/div/input").send_keys(Keys.DELETE)
driver.find_element(By.XPATH, "//*[@id='__layout']/div/div[3]/div/div/div[2]/div/div/div/div[2]/form/div/div/input").send_keys(TEST_NEW_PHONE)
driver.find_element(By.XPATH, "//*[@id='__layout']/div/div[3]/div/div/div[2]/div/div/div/div[2]/form/button").click()
time.sleep(3)
driver.find_element(By.XPATH, ".//*[@id='__layout']/div/div[1]/div/div[2]").click()
time.sleep(3)
driver.find_element(By.XPATH, "//*[@id='__layout']/div/div[1]/div/div[1]/div[1]/div/div").click()

# Delete passport in admin panel
driver.get("https://adminqa.neapro.site/documents?q%5Buser_id_eq%5D=1993&commit=%D0%A4%D0%B8%D0%BB%D1%8C%D1%82%D1%80%D0%BE%D0%B2%D0%B0%D1%82%D1%8C&order=id_desc")
driver.find_element(By.XPATH, "/html/body/div/div[4]/div[1]/div/form/div[2]/div[1]/div/div/table/tbody/tr[1]/td[7]/div/a[3]").click()
driver.switch_to.alert.accept()
