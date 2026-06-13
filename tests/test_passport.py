"""Tests for the passport form module."""

from unittest.mock import MagicMock, call, patch

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from src.passport import (
    attach_passport_file,
    fill_contact_info,
    fill_passport_details,
    fill_personal_info,
    open_passport_form,
    submit_passport_form,
)


class TestOpenPassportForm:
    """Tests for open_passport_form function."""

    def test_maximizes_window(self, mock_driver):
        open_passport_form(mock_driver)
        mock_driver.maximize_window.assert_called_once()

    def test_clicks_passport_document_tile(self, mock_driver):
        open_passport_form(mock_driver)

        calls = mock_driver.find_element.call_args_list
        expected = call(
            By.CSS_SELECTOR,
            ".form:nth-child(2) .document-tile:nth-child(1) > .document-name",
        )
        assert expected in calls


class TestFillPersonalInfo:
    """Tests for fill_personal_info function."""

    @patch("src.passport.time.sleep")
    def test_fills_surname(self, mock_sleep, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        fill_personal_info(mock_driver, "Иванов", "Иван", "Иванович", "01.01.1990")

        calls = mock_driver.find_element.call_args_list
        assert call(By.ID, "surname") in calls

    @patch("src.passport.time.sleep")
    def test_fills_name(self, mock_sleep, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        fill_personal_info(mock_driver, "Иванов", "Иван", "Иванович", "01.01.1990")

        calls = mock_driver.find_element.call_args_list
        assert call(By.ID, "name") in calls

    @patch("src.passport.time.sleep")
    def test_fills_patronymic(self, mock_sleep, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        fill_personal_info(mock_driver, "Иванов", "Иван", "Иванович", "01.01.1990")

        calls = mock_driver.find_element.call_args_list
        assert call(By.ID, "patronymic") in calls

    @patch("src.passport.time.sleep")
    def test_fills_birthday(self, mock_sleep, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        fill_personal_info(mock_driver, "Иванов", "Иван", "Иванович", "01.01.1990")

        calls = mock_driver.find_element.call_args_list
        birthday_call = call(By.XPATH, '//*[@id="birthday"]/div/input')
        assert birthday_call in calls

    @patch("src.passport.time.sleep")
    def test_waits_after_birthday_selection(self, mock_sleep, mock_driver):
        fill_personal_info(mock_driver, "Иванов", "Иван", "Иванович", "01.01.1990")
        mock_sleep.assert_called()


class TestFillPassportDetails:
    """Tests for fill_passport_details function."""

    def test_fills_passport_series(self, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        fill_passport_details(
            mock_driver, "1234", "567890", "25.10.2005", "123456", "12345678910", "УВД"
        )

        calls = mock_driver.find_element.call_args_list
        assert call(By.ID, "passportSeries") in calls

    def test_clears_series_before_filling(self, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        fill_passport_details(
            mock_driver, "1234", "567890", "25.10.2005", "123456", "12345678910", "УВД"
        )

        element.clear.assert_called()

    def test_fills_passport_number(self, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        fill_passport_details(
            mock_driver, "1234", "567890", "25.10.2005", "123456", "12345678910", "УВД"
        )

        calls = mock_driver.find_element.call_args_list
        assert call(By.ID, "passportNumber") in calls

    def test_fills_date_of_issue(self, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        fill_passport_details(
            mock_driver, "1234", "567890", "25.10.2005", "123456", "12345678910", "УВД"
        )

        calls = mock_driver.find_element.call_args_list
        assert call(By.XPATH, '//*[@id="dateOfIssue"]/div/input') in calls

    def test_fills_code_with_select_all_first(self, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        fill_passport_details(
            mock_driver, "1234", "567890", "25.10.2005", "123456", "12345678910", "УВД"
        )

        calls = mock_driver.find_element.call_args_list
        assert call(By.ID, "code") in calls

    def test_fills_card_id(self, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        fill_passport_details(
            mock_driver, "1234", "567890", "25.10.2005", "123456", "12345678910", "УВД"
        )

        calls = mock_driver.find_element.call_args_list
        assert call(By.ID, "cardId") in calls

    def test_fills_issued_by(self, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        fill_passport_details(
            mock_driver, "1234", "567890", "25.10.2005", "123456", "12345678910", "УВД"
        )

        calls = mock_driver.find_element.call_args_list
        assert call(By.ID, "issued") in calls


class TestFillContactInfo:
    """Tests for fill_contact_info function."""

    @patch("src.passport.WebDriverWait")
    @patch("src.passport.EC")
    @patch("src.passport.time.sleep")
    def test_fills_phone_number(self, mock_sleep, mock_ec, mock_wait, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element
        mock_wait.return_value.until.return_value = True

        fill_contact_info(mock_driver, "9991234567", "г Рыбинск, ул Ленина, д 1")

        calls = mock_driver.find_element.call_args_list
        assert call(By.ID, "phone") in calls

    @patch("src.passport.WebDriverWait")
    @patch("src.passport.EC")
    @patch("src.passport.time.sleep")
    def test_fills_address(self, mock_sleep, mock_ec, mock_wait, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element
        mock_wait.return_value.until.return_value = True

        fill_contact_info(mock_driver, "9991234567", "г Рыбинск, ул Ленина, д 1")

        calls = mock_driver.find_element.call_args_list
        address_call = call(By.XPATH, "//*[@id='address']/div/div/input")
        assert address_call in calls

    @patch("src.passport.WebDriverWait")
    @patch("src.passport.EC")
    @patch("src.passport.time.sleep")
    def test_waits_for_suggestions_dropdown(
        self, mock_sleep, mock_ec, mock_wait, mock_driver
    ):
        element = MagicMock()
        mock_driver.find_element.return_value = element
        mock_wait.return_value.until.return_value = True

        fill_contact_info(mock_driver, "9991234567", "г Рыбинск, ул Ленина, д 1")

        mock_wait.assert_called_once_with(mock_driver, 2)

    @patch("src.passport.WebDriverWait")
    @patch("src.passport.EC")
    @patch("src.passport.time.sleep")
    def test_selects_first_suggestion(
        self, mock_sleep, mock_ec, mock_wait, mock_driver
    ):
        element = MagicMock()
        mock_driver.find_element.return_value = element
        mock_wait.return_value.until.return_value = True

        fill_contact_info(mock_driver, "9991234567", "г Рыбинск, ул Ленина, д 1")

        element.send_keys.assert_any_call(Keys.ARROW_DOWN)
        element.send_keys.assert_any_call(Keys.ENTER)


class TestAttachPassportFile:
    """Tests for attach_passport_file function."""

    @patch("src.passport.time.sleep")
    def test_finds_file_input(self, mock_sleep, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        attach_passport_file(mock_driver, "/path/to/file.jpg")

        calls = mock_driver.find_element.call_args_list
        assert any("input[type=file]" in str(c) for c in calls)

    @patch("src.passport.time.sleep")
    def test_sends_file_path_to_input(self, mock_sleep, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        attach_passport_file(mock_driver, "/path/to/file.jpg")

        element.send_keys.assert_called_once_with("/path/to/file.jpg")

    @patch("src.passport.time.sleep")
    def test_waits_after_upload(self, mock_sleep, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        attach_passport_file(mock_driver, "/path/to/file.jpg")

        mock_sleep.assert_called()


class TestSubmitPassportForm:
    """Tests for submit_passport_form function."""

    def test_clicks_submit_button(self, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        submit_passport_form(mock_driver)

        mock_driver.find_element.assert_called_once()
        element.click.assert_called_once()
