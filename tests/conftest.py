"""Shared test fixtures for the auto-test suite."""

from unittest.mock import MagicMock, patch

import pytest


@pytest.fixture
def mock_driver():
    """Create a mock Selenium WebDriver with common element methods."""
    driver = MagicMock()
    element = MagicMock()
    driver.find_element.return_value = element
    driver.find_elements.return_value = [element]
    return driver


@pytest.fixture
def mock_element():
    """Create a mock WebElement."""
    element = MagicMock()
    element.text = ""
    element.is_displayed.return_value = True
    element.is_enabled.return_value = True
    return element


@pytest.fixture
def mock_alert():
    """Create a mock Alert."""
    alert = MagicMock()
    return alert
