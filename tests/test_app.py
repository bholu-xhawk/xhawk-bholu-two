from fastapi.testclient import TestClient

from app.main import app, is_palindrome

client = TestClient(app)


def test_is_palindrome_returns_true_for_exact_palindrome():
    assert is_palindrome("racecar") is True


def test_is_palindrome_returns_false_for_non_palindrome():
    assert is_palindrome("python") is False


def test_is_palindrome_treats_empty_string_as_palindrome():
    assert is_palindrome("") is True


def test_is_palindrome_is_case_sensitive():
    assert is_palindrome("Racecar") is False


def test_root():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json() == {"message": "Hello, World!"}
