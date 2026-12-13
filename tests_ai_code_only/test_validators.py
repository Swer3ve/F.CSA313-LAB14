
from validators import is_valid_email, password_strength


# is_valid_email tests
def test_valid_email():
    assert is_valid_email("user@gmail.com") is True


def test_email_without_at():
    assert is_valid_email("usergmail.com") is False


def test_email_with_test_domain():
    assert is_valid_email("user@test.com") is False


def test_email_with_other_domain():
    assert is_valid_email("user@example.org") is True


# password_strength tests
def test_password_too_short():
    assert password_strength("abc123") == "weak"


def test_password_with_letters_and_digits():
    assert password_strength("password123") == "strong"


def test_password_only_letters():
    assert password_strength("password") == "medium"


def test_password_only_digits():
    assert password_strength("12345678") == "medium"


def test_password_exactly_8_characters():
    assert password_strength("abc12345") == "strong"
