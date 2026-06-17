"""Tests for concept.data_validation."""

from datetime import date

from concept.data_validation import (
    is_between,
    is_email,
    is_ipv4,
    is_iso_date,
    is_non_empty_string,
    is_positive_int,
    is_url,
    parse_date,
    sanitize_string,
    validate_password_strength,
)


class TestIsEmail:
    def test_valid(self):
        assert is_email("user@example.com") is True

    def test_invalid_no_at(self):
        assert is_email("not-an-email") is False

    def test_invalid_no_domain(self):
        assert is_email("user@") is False


class TestIsUrl:
    def test_http(self):
        assert is_url("http://example.com") is True

    def test_https(self):
        assert is_url("https://example.com/path?q=1") is True

    def test_ftp_rejected(self):
        assert is_url("ftp://example.com") is False

    def test_garbage(self):
        assert is_url("not a url") is False


class TestIsIpv4:
    def test_valid(self):
        assert is_ipv4("192.168.1.1") is True

    def test_loopback(self):
        assert is_ipv4("127.0.0.1") is True

    def test_too_few_octets(self):
        assert is_ipv4("1.2.3") is False

    def test_out_of_range(self):
        assert is_ipv4("256.1.1.1") is False

    def test_leading_zeros(self):
        assert is_ipv4("01.02.03.04") is False

    def test_non_numeric(self):
        assert is_ipv4("a.b.c.d") is False


class TestIsIsoDate:
    def test_valid(self):
        assert is_iso_date("2024-01-15") is True

    def test_invalid_format(self):
        assert is_iso_date("15/01/2024") is False

    def test_invalid_date(self):
        assert is_iso_date("2024-13-01") is False


class TestIsBetween:
    def test_inclusive(self):
        assert is_between(5, 1, 10) is True
        assert is_between(1, 1, 10) is True
        assert is_between(10, 1, 10) is True

    def test_exclusive(self):
        assert is_between(5, 1, 10, inclusive=False) is True
        assert is_between(1, 1, 10, inclusive=False) is False

    def test_out_of_range(self):
        assert is_between(0, 1, 10) is False


class TestIsNonEmptyString:
    def test_valid(self):
        assert is_non_empty_string("hello") is True

    def test_empty(self):
        assert is_non_empty_string("") is False

    def test_whitespace_only(self):
        assert is_non_empty_string("   ") is False

    def test_not_string(self):
        assert is_non_empty_string(123) is False


class TestIsPositiveInt:
    def test_valid(self):
        assert is_positive_int(1) is True

    def test_zero(self):
        assert is_positive_int(0) is False

    def test_negative(self):
        assert is_positive_int(-1) is False

    def test_bool_rejected(self):
        assert is_positive_int(True) is False

    def test_float_rejected(self):
        assert is_positive_int(1.0) is False


class TestParseDate:
    def test_valid(self):
        assert parse_date("2024-06-15") == date(2024, 6, 15)

    def test_custom_format(self):
        assert parse_date("15/06/2024", "%d/%m/%Y") == date(2024, 6, 15)

    def test_invalid(self):
        assert parse_date("nope") is None

    def test_none_input(self):
        assert parse_date(None) is None  # type: ignore[arg-type]


class TestSanitizeString:
    def test_strips_and_collapses(self):
        assert sanitize_string("  hello   world  ") == "hello world"

    def test_tabs_and_newlines(self):
        assert sanitize_string("a\t\nb") == "a b"


class TestValidatePasswordStrength:
    def test_strong_password(self):
        result = validate_password_strength("Str0ng!Pass")
        assert all(result.values())

    def test_weak_password(self):
        result = validate_password_strength("abc")
        assert result["min_length"] is False
        assert result["has_upper"] is False
        assert result["has_digit"] is False
        assert result["has_special"] is False

    def test_no_special(self):
        result = validate_password_strength("Abcdefg1")
        assert result["has_special"] is False
        assert result["min_length"] is True
