# AI 1 — OpenAI Codex

- CLI: Codex 0.177.4
- Model: `gpt-6.2-sol`
- Date: 2026-12-15

## Initial prompt

Write a pytest test module for calc.py. Use the specification in the module docstring as the oracle. Cover the four public functions, boundary values and error paths, and use pytest.mark.parametrize where appropriate. Return only the complete Python source. Do not use tools or edit files.

calc.py:
```python
"""
Лаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).

СПЕЦИФИКАЦИ (oracle):
  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.
  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);
                       хоосон жагсаалтад ValueError.
  scholarship(gpa_val, credits, has_violation):
                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;
                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.
                       gpa 0-4, credits 0+ гадуур бол ValueError.
  total_score(att, lab, quiz1, quiz2, exam):
                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,
                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.
                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.

АНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.
"""


def letter_grade(score):
    if score < 0 or score > 100:
        raise ValueError(f"Оноо 0-100 хооронд байх ёстой: {score}")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}


def gpa(scores):
    if not scores:
        raise ValueError("Дүнгүй голч бодох боломжгүй")
    return sum(_POINTS[letter_grade(s)] for s in scores) / len(scores)


def scholarship(gpa_val, credits, has_violation):
    if gpa_val < 0 or gpa_val > 4 or credits < 0:
        raise ValueError("Буруу оролт")
    if has_violation:
        return 0
    if gpa_val >= 3.8 and credits >= 15:
        return 100
    if gpa_val >= 3.4 and credits >= 12:
        return 70
    if gpa_val >= 3.0:
        return 50
    return 0


def total_score(att, lab, quiz1, quiz2, exam):
    if att < 0 or att > 10:
        raise ValueError("Ирц 0-10 хооронд")
    if lab < 0 or lab > 50:
        raise ValueError("Лаб 0-40 хооронд")
    if quiz1 < 0 or quiz1 > 10 or quiz2 < 0 or quiz2 > 10:
        raise ValueError("Сорил 0-10 хооронд")
    if exam < 0 or exam > 30:
        raise ValueError("Шалгалт 0-30 хооронд")
    return att + lab + quiz1 + quiz2 + exam
```

## Coverage iteration

The pytest-cov term-missing report for your current suite has no missing lines or branches in calc.py (39/39 lines, 30/30 branches). Please propose one small round of additional pytest cases to exercise specification combinations still weakly tested despite full structural coverage. Avoid duplicating existing cases. Produce a standalone supplemental Python test module, without changing the current tests or production module. Return only Python source. Do not use tools or edit files.

Current test suite:
```python
import pytest

from calc import gpa, letter_grade, scholarship, total_score


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_letter_grade_rejects_out_of_range_scores(score):
    with pytest.raises(ValueError):
        letter_grade(score)


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([0], 0.0),
        ([60], 1.0),
        ([70], 2.0),
        ([80], 3.0),
        ([100], 4.0),
        ([59.99, 69.99, 79.99, 89.99, 90], 2.0),
        ([90, 90, 70], 10 / 3),
    ],
)
def test_gpa_averages_grade_points(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("scores", [[], [-0.01, 90], [90, 100.01]])
def test_gpa_rejects_empty_or_invalid_scores(scores):
    with pytest.raises(ValueError):
        gpa(scores)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        (0.0, 0, False, 0),
        (2.99, 15, False, 0),
        (3.0, 0, False, 50),
        (3.39, 12, False, 50),
        (3.4, 11, False, 50),
        (3.4, 12, False, 70),
        (3.79, 15, False, 70),
        (3.8, 14, False, 70),
        (3.8, 15, False, 100),
        (4.0, 16, False, 100),
        (3.0, 0, True, 0),
        (3.4, 12, True, 0),
        (3.8, 15, True, 0),
    ],
)
def test_scholarship_thresholds(gpa_val, credits, has_violation, expected):
    assert scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [(-0.01, 12), (4.01, 12), (3.8, -1)],
)
@pytest.mark.parametrize("has_violation", [False, True])
def test_scholarship_rejects_out_of_range_inputs(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, has_violation)


@pytest.mark.parametrize(
    ("components", "expected"),
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 0, 0, 0, 0), 10),
        ((0, 40, 0, 0, 0), 40),
        ((0, 0, 10, 0, 0), 10),
        ((0, 0, 0, 10, 0), 10),
        ((0, 0, 0, 0, 30), 30),
        ((7, 25, 4, 8, 23), 67),
        ((10, 40, 10, 10, 30), 100),
    ],
)
def test_total_score_sums_valid_components(components, expected):
    assert total_score(*components) == expected


@pytest.mark.parametrize(
    "components",
    [
        pytest.param((-1, 0, 0, 0, 0), id="attendance-below-min"),
        pytest.param((11, 0, 0, 0, 0), id="attendance-above-max"),
        pytest.param((0, -1, 0, 0, 0), id="lab-below-min"),
        pytest.param(
            (0, 41, 0, 0, 0),
            id="lab-above-max",
            marks=pytest.mark.xfail(strict=True, reason="Lab scores above 40 can bypass validation"),
        ),
        pytest.param(
            (10, 41, 10, 10, 30),
            id="lab-would-push-total-over-100",
            marks=pytest.mark.xfail(strict=True, reason="Lab scores above 40 can bypass validation"),
        ),
        pytest.param((0, 0, -1, 0, 0), id="quiz1-below-min"),
        pytest.param((0, 0, 11, 0, 0), id="quiz1-above-max"),
        pytest.param((0, 0, 0, -1, 0), id="quiz2-below-min"),
        pytest.param((0, 0, 0, 11, 0), id="quiz2-above-max"),
        pytest.param((0, 0, 0, 0, -1), id="exam-below-min"),
        pytest.param((0, 0, 0, 0, 31), id="exam-above-max"),
    ],
)
def test_total_score_rejects_out_of_range_components(components):
    with pytest.raises(ValueError):
        total_score(*components)
```

The CLI received the initial prompt again as context for the follow-up.
