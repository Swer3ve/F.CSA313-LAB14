"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
import pytest

from check_staff import (check_uniqueness, check_completeness, check_validity,
                         check_consistency, check_accuracy, check_timeliness, k_anonymity)

UNITS = {"U01": "Компьютерийн ухааны тэнхим", "U02": "Программ хангамжийн тэнхим"}


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []


def lines(found):
    return [n for n, _ in found]


def codes(found):
    return [why.split()[0] for _, why in found]


# ---------------------------------------------------------------- Uniqueness U2
def test_u2_same_id_different_person_flags_lower_row():
    rows = rows_of(row(), row(lastname="Дорж", firstname="Сүх", email="sukh.d@example.edu"))
    assert check_uniqueness(rows) == [(3, "U2 staff_id S10001 өөр хүнд давхар олгогдсон")]


def test_u2_same_id_same_person_with_extra_space_is_not_u2():
    # Нэрийн зай бол K2; нэг хүн хэвээр тул U2 биш
    rows = rows_of(row(), row(firstname="Болд ", room="305"))
    assert check_uniqueness(rows) == []


# ---------------------------------------------------------------- Completeness
@pytest.mark.parametrize("value", ["", "   ", "-", "0", "мэдээлэл байхгүй", "мэдээлэл байхгvй"])
def test_c1_required_field_placeholders_found(value):
    assert codes(check_completeness(rows_of(row(email=value)))) == ["C1"]


def test_c2_optional_placeholder_found_but_true_empty_allowed():
    rows = rows_of(row(room="мэдээлэл байхгvй"), row(ext_phone="0"), row(room="", ext_phone=""))
    assert lines(check_completeness(rows)) == [2, 3]


def test_completeness_clean_row_not_flagged():
    assert check_completeness(rows_of(row())) == []


# ---------------------------------------------------------------- Validity
@pytest.mark.parametrize("email,code", [
    ("a@example.edu; b@example.edu", "V2"),
    ("a@example.edu, b@example.edu", "V2"),
    ("a@example.edu b@example.edu", "V2"),
    ("a@@example.edu", "V3"),
    ("a.example.edu", "V3"),
    ("a@example", "V3"),
    ("a@example.edu.", "V3"),
])
def test_v_email_problems_found(email, code):
    assert codes(check_validity(rows_of(row(email=email)))) == [code]


@pytest.mark.parametrize("field,value,code", [
    ("staff_id", "S1001", "V1"),
    ("ext_phone", "12345", "V4"),
    ("room", "30", "V5"),
    ("room", "321a", "V5"),          # латин a
    ("hire_date", "2019/03/15", "V6"),
    ("hire_date", "2026-13-01", "V6"),
    ("hire_date", "2026-09-02", "V7"),  # as-of-оос 1 өдөр хойш
    ("updated_at", "01.03.2026", "V8"),
])
def test_v_format_and_range_found(field, value, code):
    assert codes(check_validity(rows_of(row(**{field: value})))) == [code]


def test_v_boundaries_and_placeholders_not_flagged():
    rows = rows_of(row(hire_date="2026-09-01"),            # яг as-of — зөвшөөрнө
                   row(room="321а"),                        # кирилл а
                   row(email="", room="-", ext_phone="0"))  # Completeness-д тоологдоно, давхар биш
    assert check_validity(rows) == []


# ---------------------------------------------------------------- Consistency
@pytest.mark.parametrize("kw,code", [
    ({"firstname": "Эpдэнэ"}, "K1"),        # латин p
    ({"lastname": "Tэмүүлэн"}, "K1"),       # латин T
    ({"firstname": " Болд"}, "K2"),
    ({"lastname": "Бат  "}, "K2"),
    ({"job_title": "Ахлах Багш"}, "K3"),
    ({"education": "MSc"}, "K4"),
    ({"education": "Магистр "}, "K4"),
    ({"education": "магистр"}, "K4"),
])
def test_k_inconsistencies_found(kw, code):
    assert codes(check_consistency(rows_of(row(**kw)))) == [code]


def test_k_clean_names_and_lists_not_flagged():
    rows = rows_of(row(), row(lastname="Цэрэн-Очир", job_title="Ахлах мэргэжилтэн", education="Доктор"))
    assert check_consistency(rows) == []


# ---------------------------------------------------------------- Accuracy
def test_a_unknown_unit_and_name_mismatch_found():
    rows = rows_of(row(unit_id="U99"), row(unit_name="Программ хангамжийн тэнхим"),
                   row(unit_name="Компьютерийн ухааны тэнхим "))
    assert codes(check_accuracy(rows, UNITS)) == ["A1", "A2", "A2"]


def test_a_matching_unit_not_flagged():
    rows = rows_of(row(), row(unit_id="U02", unit_name="Программ хангамжийн тэнхим"))
    assert check_accuracy(rows, UNITS) == []


# ---------------------------------------------------------------- Timeliness
def test_t1_stale_found_day_before_boundary():
    assert lines(check_timeliness(rows_of(row(updated_at="2024-08-31")))) == [2]


def test_t1_boundary_and_invalid_date_not_flagged():
    # 2024-09-01 яг 2 жил — хуучирсан биш; формат буруу огноо нь V8, T1 биш
    rows = rows_of(row(updated_at="2024-09-01"), row(updated_at="01.01.2019"))
    assert check_timeliness(rows) == []


# ---------------------------------------------------------------- k-anonymity
def test_k_anonymity_unique_combo_found_shared_combo_not():
    rows = rows_of(row(), row(staff_id="S10002"), row(staff_id="S10003", education="Доктор"))
    assert k_anonymity(rows) == [4]
