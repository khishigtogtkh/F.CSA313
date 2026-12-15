"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import (
    check_accuracy,
    check_completeness,
    check_consistency,
    check_timeliness,
    check_uniqueness,
    check_validity,
    k_anonymity,
)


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

def codes(found):
    return {(number, reason.split()[0]) for number, reason in found}


def test_u2_reports_the_later_owner():
    assert codes(check_uniqueness(rows_of(row(), row(firstname="Сүх")))) == {(3, "U2")}


def test_completeness_finds_blank_and_mixed_script_placeholder():
    found = check_completeness(rows_of(row(email=" ", room="мэдээлэл байхгvй")))
    assert codes(found) == {(2, "C1"), (2, "C2")}


def test_completeness_allows_missing_optional_values():
    assert check_completeness(rows_of(row(room="", ext_phone=""))) == []


def test_validity_finds_formats_and_out_of_range_dates():
    bad = row(
        staff_id="S1", email="a@b.co;c@d.co", ext_phone="01234",
        room="304a", hire_date="2026-09-02", updated_at="2026-02-30",
    )
    assert codes(check_validity(rows_of(bad))) == {
        (2, f"V{i}") for i in range(1, 7)
    }


def test_validity_accepts_boundaries_and_skips_missing_values():
    clean = row(hire_date="2026-09-01", room="321а", ext_phone="0123")
    assert check_validity(rows_of(clean, row(email="-", updated_at=""))) == []


def test_consistency_finds_mixed_script_and_unknown_categories():
    bad = row(firstname="Бoлд", lastname=" Бат", job_title="Сургагч", education="магистр")
    found = check_consistency(rows_of(bad))
    assert codes(found) == {(2, "S1"), (2, "S2"), (2, "S3")}
    assert len(found) == 4


def test_consistency_accepts_cyrillic_hyphen_and_allowed_categories():
    assert check_consistency(rows_of(row(firstname="Бат-Эрдэнэ"), row(education="-"))) == []


def test_accuracy_reports_unknown_id_and_mismatched_name():
    units = {"U01": row()["unit_name"]}
    found = check_accuracy(rows_of(row(unit_id="U99"), row(unit_name="Буруу нэр")), units)
    assert codes(found) == {(2, "A1"), (3, "A2")}


def test_accuracy_accepts_exact_match_and_skips_missing_name():
    units = {"U01": row()["unit_name"]}
    assert check_accuracy(rows_of(row(), row(unit_name="-")), units) == []


def test_timeliness_reports_one_day_before_cutoff():
    assert codes(check_timeliness(rows_of(row(updated_at="2024-08-31")))) == {(2, "T1")}


def test_timeliness_accepts_cutoff_and_leaves_invalid_dates_to_validity():
    assert check_timeliness(rows_of(row(updated_at="2024-09-01"), row(updated_at="oops"))) == []


def test_k_anonymity_returns_only_the_singleton_line():
    assert k_anonymity(rows_of(row(), row(firstname="Сүх"), row(education="Доктор"))) == [4]
