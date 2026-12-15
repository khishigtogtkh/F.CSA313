"""AI-аар бэлтгэсэн жишээ шалгагч. Оюутны өөрийн хувилбар шаардлагатай."""
import argparse
import csv
import re
from collections import defaultdict

FIELDS = ("name", "email", "age", "country", "role")
EMAIL = re.compile(r"[^\s@,;]+@[^\s@.,;]+(?:\.[^\s@.,;]+)+")


def inspect(path):
    problems = []
    emails = defaultdict(list)
    with open(path, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        if tuple(reader.fieldnames or ()) != FIELDS:
            return ["Мөр 1: буруу CSV толгой"]
        count = 0
        while True:
            line = reader.line_num + 1
            row = next(reader, None)
            if row is None:
                break
            count += 1
            for field in FIELDS:
                if not (row[field] or "").strip():
                    problems.append(f"Мөр {line}: {field} хоосон")
            email = (row["email"] or "").strip()
            if email:
                emails[email.casefold()].append(line)
                if not EMAIL.fullmatch(email):
                    problems.append(f"Мөр {line}: email формат буруу ({email})")
            age = (row["age"] or "").strip()
            if age and (not re.fullmatch(r"[0-9]{1,3}", age) or not 0 < int(age) < 120):
                problems.append(f"Мөр {line}: age={age} — 1–119 бүхэл тоо шаардлагатай")
    if count != 20:
        problems.insert(0, f"Мөрийн тоо {count}; 20 өгөгдлийн мөр шаардлагатай")
    for email, lines in emails.items():
        if len(lines) > 1:
            numbers = ", ".join(map(str, lines))
            problems.append(f"Мөр {numbers}: {email} давхардсан")
    return problems


def main():
    parser = argparse.ArgumentParser(description="Lab 14 CSV чанарын шалгалт")
    parser.add_argument("csv_file")
    args = parser.parse_args()
    problems = inspect(args.csv_file)
    for problem in problems:
        print(problem)
    print(f"Нийт асуудал: {len(problems)}")
    return int(bool(problems))


if __name__ == "__main__":
    raise SystemExit(main())
