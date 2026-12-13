"""
AI-аар үүсгэсэн тест (Claude Opus 5.5, 2026-12-13) — validators.py-ийн
docstring СПЕЦИФИКАЦИЙН дагуу. Код спецификациас зөрвөл тест нь
спецификацийг баримтална.
"""
import pytest

from validators import is_valid_email, password_strength


# ---------------------------------------------------------------- is_valid_email
@pytest.mark.parametrize("email", [
    "user@example.com",
    "a@b.co",
    "first.last@mail.example.org",
    "user@test.co",          # test.com биш
])
def test_valid_emails_are_accepted(email):
    assert is_valid_email(email) is True


# Дүрэм 1: '@' яг НЭГ
@pytest.mark.parametrize("email", [
    "userexample.com",       # 0 ширхэг
    "user@@example.com",     # 2 ширхэг
    "a@b@example.com",       # 2 ширхэг
])
def test_rule1_exactly_one_at(email):
    assert is_valid_email(email) is False


# Дүрэм 2: '@'-ийн дараа дор хаяж нэг '.'
@pytest.mark.parametrize("email", [
    "user@example",
    "user@localhost",
    "user.name@examplecom",  # '.' нь зөвхөн '@'-ийн ӨМНӨ байна
])
def test_rule2_domain_needs_dot(email):
    assert is_valid_email(email) is False


# Дүрэм 3: '@'-ийн өмнөх хэсэг хоосон биш
def test_rule3_empty_local_part():
    assert is_valid_email("@example.com") is False


# Дүрэм 4: test.com домэйн хүлээж авахгүй
def test_rule4_test_com_rejected():
    assert is_valid_email("user@test.com") is False


def test_rule4_test_com_case_insensitive():
    # Домэйн нэр том/жижиг үсэг ялгадаггүй тул TEST.COM ч мөн test.com
    assert is_valid_email("A@TEST.COM") is False


def test_domain_starting_with_dot_follows_literal_spec():
    # Засвар (оюутан): спецификаци зөвхөн "дор хаяж нэг '.'" гэдэг; "b.co" нь
    # жишээ, дүрэм биш. "a@.com" үгчлэн хангана → True (AI хатуу тайлбар зохиосон).
    assert is_valid_email("a@.com") is True


def test_empty_string_rejected():
    assert is_valid_email("") is False


# ---------------------------------------------------------------- password_strength
@pytest.mark.parametrize("pw", ["", "a", "abc1234", "1234567"])
def test_short_passwords_are_weak(pw):
    assert password_strength(pw) == "weak"


@pytest.mark.parametrize("pw", ["abcdefgh", "12345678", "abcdefghij", "!!!!!!!!"])
def test_length_ok_but_missing_digit_or_letter_is_medium(pw):
    assert password_strength(pw) == "medium"


@pytest.mark.parametrize("pw", ["abcdefg1", "1234567a", "Passw0rd!"])
def test_length_ok_with_digit_and_letter_is_strong(pw):
    assert password_strength(pw) == "strong"


def test_boundary_7_chars_with_digit_and_letter_is_weak():
    assert password_strength("abc1234") == "weak"


def test_boundary_exactly_8_chars_is_not_weak():
    assert password_strength("abcd1234") == "strong"
