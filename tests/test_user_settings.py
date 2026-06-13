"""Tests for the user settings module."""

from unittest.mock import MagicMock, call, patch

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from src.config import BASE_URL, CABINET_SECURITY_PATH
from src.user_settings import change_phone_number, navigate_to_security_settings


class TestNavigateToSecuritySettings:
    """Tests for navigate_to_security_settings function."""

    @patch("src.user_settings.time.sleep")
    def test_navigates_to_correct_url(self, mock_sleep, mock_driver):
        navigate_to_security_settings(mock_driver)

        mock_driver.get.assert_called_once_with(
            f"{BASE_URL}{CABINET_SECURITY_PATH}"
        )

    @patch("src.user_settings.time.sleep")
    def test_waits_for_page_load(self, mock_sleep, mock_driver):
        navigate_to_security_settings(mock_driver)

        mock_sleep.assert_called()


class TestChangePhoneNumber:
    """Tests for change_phone_number function."""

    @patch("src.user_settings.time.sleep")
    def test_clicks_phone_section(self, mock_sleep, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        change_phone_number(mock_driver, "9996663311")

        calls = mock_driver.find_element.call_args_list
        assert any("div[1]/div[1]" in str(c) for c in calls)

    @patch("src.user_settings.time.sleep")
    def test_clears_existing_phone(self, mock_sleep, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        change_phone_number(mock_driver, "9996663311")

        element.send_keys.assert_any_call(Keys.CONTROL + "a")
        element.send_keys.assert_any_call(Keys.DELETE)

    @patch("src.user_settings.time.sleep")
    def test_enters_new_phone_number(self, mock_sleep, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        change_phone_number(mock_driver, "9996663311")

        element.send_keys.assert_any_call("9996663311")

    @patch("src.user_settings.time.sleep")
    def test_clicks_submit_button(self, mock_sleep, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        change_phone_number(mock_driver, "9996663311")

        calls = mock_driver.find_element.call_args_list
        assert any("form/button" in str(c) for c in calls)

    @patch("src.user_settings.time.sleep")
    def test_waits_between_actions(self, mock_sleep, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        change_phone_number(mock_driver, "9996663311")

        assert mock_sleep.call_count >= 2

    @patch("src.user_settings.time.sleep")
    def test_clicks_phone_input(self, mock_sleep, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        change_phone_number(mock_driver, "9996663311")

        element.click.assert_called()

    @patch("src.user_settings.time.sleep")
    def test_different_phone_number(self, mock_sleep, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        change_phone_number(mock_driver, "1112223344")

        element.send_keys.assert_any_call("1112223344")
