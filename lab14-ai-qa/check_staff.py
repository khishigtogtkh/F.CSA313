#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
эхний тохирох хэмжүүрт нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
from collections import Counter
from datetime import date
from unicodedata import name

AS_OF = date(2026, 9, 1)
STALE_BEFORE = date(2024, 9, 1)
OPTIONAL = {"ext_phone", "room"}
PLACEHOLDERS = {"-", "0", "мэдээлэл байхгүй", "мэдээлэл байхгvй"}
JOB_TITLES = {
    "Профессор", "Дэд профессор", "Ахлах багш", "Багш", "Туслах багш",
    "Мэргэжилтэн", "Ахлах мэргэжилтэн", "Нягтлан бодогч", "Номын санч",
    "Инженер", "Менежер",
}
EDUCATION = {"Бакалавр", "Магистр", "Доктор"}
EMAIL = r"[^\s@,;]+@[^\s@.,;]+(?:\.[^\s@.,;]+)+"


def missing(value):
    cleaned = value.strip().casefold()
    return not cleaned or cleaned in PLACEHOLDERS


def is_cyrillic_letter(char):
    return char.isalpha() and name(char, "").startswith("CYRILLIC ")


def parse_date(value):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    found = []
    seen = set()
    owners = {}
    for n, r in rows:
        key = tuple(sorted(r.items()))
        if key in seen:
            found.append((n, "U1 яг ижил мөр"))
        seen.add(key)
        staff_id = r["staff_id"]
        person = (r["lastname"], r["firstname"])
        if any(missing(value) for value in (staff_id, *person)):
            continue
        if owners.setdefault(staff_id, person) != person:
            found.append((n, "U2 staff_id өөр овог/нэртэй"))
    return found


# ------------------------------------------------------------------ Completeness
def check_completeness(rows):
    found = []
    for n, row in rows:
        for field, value in row.items():
            cleaned = value.strip().casefold()
            if cleaned in PLACEHOLDERS:
                found.append((n, f"C2 {field} орлуулагч"))
            elif not cleaned and field not in OPTIONAL:
                found.append((n, f"C1 {field} хоосон"))
    return found


# ------------------------------------------------------------------ Validity
def check_validity(rows):
    found = []
    patterns = {
        "staff_id": ("V1", r"S[0-9]{5}"),
        "email": ("V2", EMAIL),
        "ext_phone": ("V3", r"[0-9]{4}"),
    }
    for n, row in rows:
        for field, (code, pattern) in patterns.items():
            value = row[field]
            if not missing(value) and not re.fullmatch(pattern, value):
                found.append((n, f"{code} {field} формат"))
        room = row["room"]
        if not missing(room):
            digits = re.fullmatch(r"[0-9]{3}", room[:3])
            suffix_ok = len(room) == 3 or (
                len(room) == 4 and room[3].islower() and is_cyrillic_letter(room[3])
            )
            if not (digits and suffix_ok):
                found.append((n, "V4 room формат"))
        for field in ("hire_date", "updated_at"):
            if missing(row[field]):
                continue
            parsed = parse_date(row[field])
            if parsed is None:
                found.append((n, f"V5 {field} огноо"))
            elif field == "hire_date" and parsed > AS_OF:
                found.append((n, "V6 hire_date хүчинтэй огнооноос хойш"))
    return found


# ------------------------------------------------------------------ Consistency
def check_consistency(rows):
    found = []
    for n, row in rows:
        for field in ("lastname", "firstname"):
            value = row[field]
            if not missing(value) and not all(
                is_cyrillic_letter(char) or char == "-" for char in value
            ):
                found.append((n, f"S1 {field} бичлэг"))
        for field, values, code in (
            ("job_title", JOB_TITLES, "S2"),
            ("education", EDUCATION, "S3"),
        ):
            if not missing(row[field]) and row[field] not in values:
                found.append((n, f"{code} {field} жагсаалтаас гадуур"))
    return found


# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    found = []
    for n, row in rows:
        unit_id, unit_name = row["unit_id"], row["unit_name"]
        if missing(unit_id):
            continue
        if unit_id not in units:
            found.append((n, "A1 unit_id лавлахад алга"))
        elif not missing(unit_name) and unit_name != units[unit_id]:
            found.append((n, "A2 unit_name лавлахтай зөрсөн"))
    return found


# ------------------------------------------------------------------ Timeliness
def check_timeliness(rows):
    found = []
    for n, row in rows:
        updated = parse_date(row["updated_at"])
        if updated is not None and updated < STALE_BEFORE:
            found.append((n, "T1 updated_at хуучирсан"))
    return found


# ------------------------------------------------------------------ De-identification
def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    """Хагас таниулагч (qi) хослол нь ГАНЦХАН мөрт таарч буй (k=1) мөрийн дугаарууд."""
    keys = [(n, tuple(row[field] for field in qi)) for n, row in rows]
    counts = Counter(key for _, key in keys)
    return [n for n, key in keys if counts[key] == 1]


# ======================================================== Тайлангийн нэгтгэл
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    assigned = set()
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        dimension_rows = {n for n, _ in found}
        summary[dim] = len(dimension_rows - assigned)
        assigned.update(dimension_rows)
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        score = 100 * (total - b) / total if total else 100.0
        print(f"{dim:<14}{b:>15}{score:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
