import pytest

from validators import is_valid_email, password_strength


@pytest.mark.parametrize(
    ("email", "expected"),
    [
        pytest.param("a@b.co", True, id="valid"),
        pytest.param("ab.co", False, id="missing-at"),
        pytest.param("a@@b.co", False, id="multiple-at"),
        pytest.param("a@b", False, id="missing-domain-dot"),
        pytest.param("@b.co", False, id="missing-local-part"),
        pytest.param("a@test.com", False, id="blocked-domain"),
        pytest.param("a@.com", True, id="literal-domain-dot"),
        pytest.param("A@TEST.COM", True, id="literal-blocked-domain"),
    ],
)
def test_email_matches_docstring(email, expected):
    assert is_valid_email(email) is expected


@pytest.mark.parametrize(
    ("password", "expected"),
    [
        ("abcde12", "weak"),
        ("abcdef12", "strong"),
        ("abcdefgh", "medium"),
        ("12345678", "medium"),
        ("!!!!!!!!", "medium"),
        ("1234567a!", "strong"),
    ],
)
def test_password_matches_docstring(password, expected):
    assert password_strength(password) == expected
