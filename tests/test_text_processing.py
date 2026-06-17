"""Tests for concept.text_processing."""

from concept.text_processing import (
    camel_to_snake,
    extract_emails,
    mask_string,
    reverse_words,
    slugify,
    snake_to_camel,
    truncate,
    word_count,
)


class TestSlugify:
    def test_basic(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_characters(self):
        assert slugify("foo & bar!") == "foo-bar"

    def test_unicode(self):
        assert slugify("Crème brûlée") == "creme-brulee"


class TestTruncate:
    def test_no_truncation(self):
        assert truncate("short", 10) == "short"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_negative_length(self):
        import pytest

        with pytest.raises(ValueError):
            truncate("x", -1)


class TestWordCount:
    def test_basic(self):
        assert word_count("one two three") == 3

    def test_empty(self):
        assert word_count("") == 0


class TestReverseWords:
    def test_basic(self):
        assert reverse_words("hello world") == "world hello"


class TestCamelSnake:
    def test_camel_to_snake(self):
        assert camel_to_snake("camelCase") == "camel_case"

    def test_pascal_to_snake(self):
        assert camel_to_snake("PascalCase") == "pascal_case"

    def test_snake_to_camel(self):
        assert snake_to_camel("some_name") == "someName"

    def test_snake_to_pascal(self):
        assert snake_to_camel("some_name", pascal=True) == "SomeName"


class TestExtractEmails:
    def test_basic(self):
        text = "Contact us at info@example.com or admin@test.org."
        assert extract_emails(text) == ["info@example.com", "admin@test.org"]

    def test_no_emails(self):
        assert extract_emails("no emails here") == []


class TestMaskString:
    def test_basic(self):
        assert mask_string("4111111111111111") == "************1111"

    def test_short_string(self):
        assert mask_string("abc") == "abc"

    def test_custom_visible(self):
        assert mask_string("secret", visible=2) == "****et"

    def test_custom_char(self):
        assert mask_string("secret", mask_char="#") == "##cret"
