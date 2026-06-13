"""Tests for the authentication module."""

from unittest.mock import MagicMock, call, patch

import pytest
from selenium.webdriver.common.by import By

from src.auth import login_admin, login_user, logout_user
from src.config import ADMIN_URL, BASE_URL, LOGIN_PATH


class TestLoginUser:
    """Tests for login_user function."""

    @patch("src.auth.time.sleep")
    def test_login_navigates_to_login_page(self, mock_sleep, mock_driver):
        login_user(mock_driver, "user@example.com", "pass123")
        mock_driver.get.assert_called_once_with(f"{BASE_URL}{LOGIN_PATH}")

    @patch("src.auth.time.sleep")
    def test_login_enters_email(self, mock_sleep, mock_driver):
        email_element = MagicMock()
        mock_driver.find_element.return_value = email_element

        login_user(mock_driver, "user@example.com", "pass123")

        calls = mock_driver.find_element.call_args_list
        email_call = call(By.CSS_SELECTOR, ".fieldset:nth-child(1) input")
        assert email_call in calls

    @patch("src.auth.time.sleep")
    def test_login_enters_password(self, mock_sleep, mock_driver):
        password_element = MagicMock()
        mock_driver.find_element.return_value = password_element

        login_user(mock_driver, "user@example.com", "pass123")

        calls = mock_driver.find_element.call_args_list
        password_call = call(By.CSS_SELECTOR, ".fieldset:nth-child(2) input")
        assert password_call in calls

    @patch("src.auth.time.sleep")
    def test_login_clicks_submit_button(self, mock_sleep, mock_driver):
        login_user(mock_driver, "user@example.com", "pass123")

        calls = mock_driver.find_element.call_args_list
        btn_call = call(By.CSS_SELECTOR, ".btn")
        assert btn_call in calls

    @patch("src.auth.time.sleep")
    def test_login_waits_after_submit(self, mock_sleep, mock_driver):
        login_user(mock_driver, "user@example.com", "pass123")
        mock_sleep.assert_called()

    @patch("src.auth.time.sleep")
    def test_login_with_empty_email(self, mock_sleep, mock_driver):
        login_user(mock_driver, "", "pass123")
        mock_driver.get.assert_called_once()

    @patch("src.auth.time.sleep")
    def test_login_with_empty_password(self, mock_sleep, mock_driver):
        login_user(mock_driver, "user@example.com", "")
        mock_driver.get.assert_called_once()


class TestLoginAdmin:
    """Tests for login_admin function."""

    def test_admin_login_navigates_to_admin_login(self, mock_driver):
        login_admin(mock_driver, "admin@example.com", "adminpass")
        mock_driver.get.assert_called_once_with(f"{ADMIN_URL}{LOGIN_PATH}")

    def test_admin_login_fills_email_field(self, mock_driver):
        email_element = MagicMock()
        mock_driver.find_element.return_value = email_element

        login_admin(mock_driver, "admin@example.com", "adminpass")

        calls = mock_driver.find_element.call_args_list
        assert call(By.ID, "admin_email") in calls

    def test_admin_login_fills_password_field(self, mock_driver):
        password_element = MagicMock()
        mock_driver.find_element.return_value = password_element

        login_admin(mock_driver, "admin@example.com", "adminpass")

        calls = mock_driver.find_element.call_args_list
        assert call(By.ID, "admin_password") in calls

    def test_admin_login_clicks_commit(self, mock_driver):
        login_admin(mock_driver, "admin@example.com", "adminpass")

        calls = mock_driver.find_element.call_args_list
        assert call(By.NAME, "commit") in calls


class TestLogoutUser:
    """Tests for logout_user function."""

    @patch("src.auth.time.sleep")
    def test_logout_clicks_profile_menu(self, mock_sleep, mock_driver):
        logout_user(mock_driver)

        calls = mock_driver.find_element.call_args_list
        profile_call = call(
            By.XPATH, ".//*[@id='__layout']/div/div[1]/div/div[2]"
        )
        assert profile_call in calls

    @patch("src.auth.time.sleep")
    def test_logout_clicks_logout_button(self, mock_sleep, mock_driver):
        logout_user(mock_driver)

        calls = mock_driver.find_element.call_args_list
        logout_call = call(
            By.XPATH, "//*[@id='__layout']/div/div[1]/div/div[1]/div[1]/div/div"
        )
        assert logout_call in calls

    @patch("src.auth.time.sleep")
    def test_logout_waits_between_clicks(self, mock_sleep, mock_driver):
        logout_user(mock_driver)
        assert mock_sleep.call_count >= 2
