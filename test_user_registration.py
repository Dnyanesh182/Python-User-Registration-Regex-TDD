# UC10 – TDD using pytest

import pytest
from user_registration import UserRegistration, ValidationError


@pytest.fixture
def validator():
    return UserRegistration()


# ---------- First Name ----------
def test_valid_first_name(validator):
    assert validator.validate_first_name("John") is True


def test_invalid_first_name(validator):
    with pytest.raises(ValidationError):
        validator.validate_first_name("jo")


# ---------- Last Name ----------
def test_valid_last_name(validator):
    assert validator.validate_last_name("Smith") is True


def test_invalid_last_name(validator):
    with pytest.raises(ValidationError):
        validator.validate_last_name("sm")


# ---------- Email ----------
def test_valid_email(validator):
    assert validator.validate_email("john.smith@gmail.com") is True


def test_invalid_email(validator):
    with pytest.raises(ValidationError):
        validator.validate_email("john@.com")


# ---------- Mobile ----------
def test_valid_mobile(validator):
    assert validator.validate_mobile_number("91 9876543210") is True


def test_invalid_mobile(validator):
    with pytest.raises(ValidationError):
        validator.validate_mobile_number("919876543210")


# ---------- Password ----------
def test_valid_password(validator):
    assert validator.validate_password("Password1@") is True


def test_invalid_password_length(validator):
    with pytest.raises(ValidationError):
        validator.validate_password("Pass1@")


def test_invalid_password_no_uppercase(validator):
    with pytest.raises(ValidationError):
        validator.validate_password("password1@")


def test_invalid_password_no_digit(validator):
    with pytest.raises(ValidationError):
        validator.validate_password("Password@")


def test_invalid_password_multiple_special_chars(validator):
    with pytest.raises(ValidationError):
        validator.validate_password("Password1@@")