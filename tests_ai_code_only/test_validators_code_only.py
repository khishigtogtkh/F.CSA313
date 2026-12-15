import pytest

from validators import is_valid_email, password_strength


@pytest.mark.parametrize(
    ("email", "expected"),
    [
        ("a@b.co", True),
        ("ab.co", False),
        ("a@test.com", False),
        ("a@@b.co", True),
        ("a@b", True),
        ("@b.co", True),
    ],
)
def test_observed_email_behavior(email, expected):
    assert is_valid_email(email) is expected


@pytest.mark.parametrize(
    ("password", "expected"),
    [("abcde12", "weak"), ("abcdef12", "strong"), ("abcdefgh", "medium")],
)
def test_observed_password_behavior(password, expected):
    assert password_strength(password) == expected
