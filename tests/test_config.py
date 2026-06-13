"""Tests for configuration constants."""

from src.config import (
    ADMIN_URL,
    BASE_URL,
    CABINET_SECURITY_PATH,
    CABINET_SETTING_PATH,
    DEFAULT_TIMEOUT,
    LOGIN_PATH,
    LONG_WAIT,
    MEDIUM_WAIT,
    SHORT_WAIT,
)


class TestConfig:
    """Test configuration values are correctly defined."""

    def test_base_url_is_https(self):
        assert BASE_URL.startswith("https://")

    def test_admin_url_is_https(self):
        assert ADMIN_URL.startswith("https://")

    def test_login_path_starts_with_slash(self):
        assert LOGIN_PATH.startswith("/")

    def test_cabinet_setting_path_starts_with_slash(self):
        assert CABINET_SETTING_PATH.startswith("/")

    def test_cabinet_security_path_starts_with_slash(self):
        assert CABINET_SECURITY_PATH.startswith("/")

    def test_timeouts_are_positive(self):
        assert DEFAULT_TIMEOUT > 0
        assert SHORT_WAIT > 0
        assert MEDIUM_WAIT > 0
        assert LONG_WAIT > 0

    def test_timeout_ordering(self):
        assert SHORT_WAIT <= MEDIUM_WAIT <= LONG_WAIT <= DEFAULT_TIMEOUT

    def test_base_url_contains_domain(self):
        assert "neapro.site" in BASE_URL

    def test_admin_url_contains_domain(self):
        assert "neapro.site" in ADMIN_URL
