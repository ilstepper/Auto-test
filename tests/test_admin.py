"""Tests for the admin panel operations module."""

from unittest.mock import MagicMock, call, patch

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from src.admin import (
    approve_document,
    delete_document,
    filter_documents_by_user,
    navigate_to_documents,
)
from src.config import ADMIN_URL


class TestNavigateToDocuments:
    """Tests for navigate_to_documents function."""

    def test_clicks_students_link(self, mock_driver):
        navigate_to_documents(mock_driver)

        calls = mock_driver.find_element.call_args_list
        assert call(By.XPATH, "//*[@id='students']/a") in calls

    def test_clicks_documents_link(self, mock_driver):
        navigate_to_documents(mock_driver)

        calls = mock_driver.find_element.call_args_list
        assert call(By.XPATH, "//*[@id='documents']/a") in calls

    def test_clicks_in_correct_order(self, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        navigate_to_documents(mock_driver)

        calls = mock_driver.find_element.call_args_list
        students_idx = calls.index(call(By.XPATH, "//*[@id='students']/a"))
        documents_idx = calls.index(call(By.XPATH, "//*[@id='documents']/a"))
        assert students_idx < documents_idx


class TestFilterDocumentsByUser:
    """Tests for filter_documents_by_user function."""

    def test_navigates_to_filtered_url(self, mock_driver):
        filter_documents_by_user(mock_driver, 1993)

        mock_driver.get.assert_called_once()
        url = mock_driver.get.call_args[0][0]
        assert "user_id_eq%5D=1993" in url

    def test_url_contains_admin_domain(self, mock_driver):
        filter_documents_by_user(mock_driver, 1993)

        url = mock_driver.get.call_args[0][0]
        assert ADMIN_URL in url

    def test_url_contains_order_desc(self, mock_driver):
        filter_documents_by_user(mock_driver, 1993)

        url = mock_driver.get.call_args[0][0]
        assert "order=id_desc" in url

    def test_different_user_id(self, mock_driver):
        filter_documents_by_user(mock_driver, 42)

        url = mock_driver.get.call_args[0][0]
        assert "user_id_eq%5D=42" in url


class TestApproveDocument:
    """Tests for approve_document function."""

    @patch("src.admin.time.sleep")
    def test_clicks_status_dropdown(self, mock_sleep, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        approve_document(mock_driver)

        calls = mock_driver.find_element.call_args_list
        assert any("td[6]" in str(c) for c in calls)

    @patch("src.admin.time.sleep")
    def test_enters_default_status_text(self, mock_sleep, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        approve_document(mock_driver)

        element.send_keys.assert_any_call("Принят")

    @patch("src.admin.time.sleep")
    def test_enters_custom_status_text(self, mock_sleep, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        approve_document(mock_driver, status_text="Отклонён")

        element.send_keys.assert_any_call("Отклонён")

    @patch("src.admin.time.sleep")
    def test_presses_enter_to_confirm(self, mock_sleep, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        approve_document(mock_driver)

        element.send_keys.assert_any_call(Keys.ENTER)

    @patch("src.admin.time.sleep")
    def test_waits_after_clicking_dropdown(self, mock_sleep, mock_driver):
        approve_document(mock_driver)
        mock_sleep.assert_called()


class TestDeleteDocument:
    """Tests for delete_document function."""

    def test_clicks_delete_link(self, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        delete_document(mock_driver)

        calls = mock_driver.find_element.call_args_list
        assert any("td[7]" in str(c) for c in calls)

    def test_accepts_confirmation_alert(self, mock_driver):
        element = MagicMock()
        mock_driver.find_element.return_value = element

        delete_document(mock_driver)

        mock_driver.switch_to.alert.accept.assert_called_once()

    def test_clicks_before_accepting_alert(self, mock_driver):
        element = MagicMock()
        click_called = []

        def track_click():
            click_called.append(True)

        element.click.side_effect = track_click
        mock_driver.find_element.return_value = element

        delete_document(mock_driver)

        assert len(click_called) == 1
        mock_driver.switch_to.alert.accept.assert_called_once()
