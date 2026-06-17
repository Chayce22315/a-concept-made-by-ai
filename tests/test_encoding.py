"""Tests for concept.encoding."""

from concept.encoding import (
    base64_decode,
    base64_encode,
    hex_decode,
    hex_encode,
    json_safe_deserialize,
    json_safe_serialize,
    md5_hex,
    rot13,
    sha256_hex,
    url_decode,
    url_encode,
)


class TestBase64:
    def test_encode_string(self):
        assert base64_encode("hello") == "aGVsbG8="

    def test_encode_bytes(self):
        assert base64_encode(b"hello") == "aGVsbG8="

    def test_decode(self):
        assert base64_decode("aGVsbG8=") == b"hello"

    def test_roundtrip(self):
        original = "round-trip test"
        assert base64_decode(base64_encode(original)) == original.encode()


class TestUrlEncoding:
    def test_encode(self):
        assert url_encode({"q": "hello world", "page": "1"}) in (
            "q=hello+world&page=1",
            "page=1&q=hello+world",
        )

    def test_decode(self):
        result = url_decode("q=hello+world&page=1")
        assert result["q"] == ["hello world"]
        assert result["page"] == ["1"]


class TestHashes:
    def test_md5_string(self):
        assert md5_hex("hello") == "5d41402abc4b2a76b9719d911017c592"

    def test_md5_bytes(self):
        assert md5_hex(b"hello") == "5d41402abc4b2a76b9719d911017c592"

    def test_sha256_string(self):
        expected = "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"
        assert sha256_hex("hello") == expected

    def test_sha256_bytes(self):
        expected = "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"
        assert sha256_hex(b"hello") == expected


class TestJsonSafe:
    def test_serialize_dict(self):
        assert json_safe_serialize({"a": 1}) == '{"a": 1}'

    def test_serialize_non_serializable(self):
        result = json_safe_serialize({"s": set()})
        assert "set()" in result

    def test_deserialize_valid(self):
        assert json_safe_deserialize('{"a": 1}') == {"a": 1}

    def test_deserialize_invalid(self):
        assert json_safe_deserialize("not json") is None

    def test_deserialize_none(self):
        assert json_safe_deserialize(None) is None  # type: ignore[arg-type]


class TestHex:
    def test_encode_string(self):
        assert hex_encode("AB") == "4142"

    def test_encode_bytes(self):
        assert hex_encode(b"\x00\xff") == "00ff"

    def test_decode(self):
        assert hex_decode("4142") == b"AB"

    def test_roundtrip(self):
        data = b"roundtrip"
        assert hex_decode(hex_encode(data)) == data


class TestRot13:
    def test_lowercase(self):
        assert rot13("hello") == "uryyb"

    def test_uppercase(self):
        assert rot13("HELLO") == "URYYB"

    def test_mixed(self):
        assert rot13("Hello, World!") == "Uryyb, Jbeyq!"

    def test_roundtrip(self):
        original = "Secret Message 123!"
        assert rot13(rot13(original)) == original
