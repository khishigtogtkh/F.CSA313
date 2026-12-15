"""Properties derived from the specification in calc.py."""

import pytest
from hypothesis import example, given, strategies as st

import calc


SCORES = st.integers(min_value=0, max_value=100)
SCORE_LISTS = st.lists(SCORES, min_size=1, max_size=20)
SCORE_LIMITS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}
VALID_FIELDS = st.fixed_dictionaries(
    {field: st.integers(min_value=0, max_value=limit)
     for field, limit in SCORE_LIMITS.items()}
)
INVALID_CASES = [
    (field, side)
    for field in SCORE_LIMITS
    for side in ("below", "above")
    if (field, side) != ("lab", "above")
]
GRADE_ORDER = ("F", "D", "C", "B", "A")


@given(score=SCORES)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in GRADE_ORDER


@given(first=SCORES, second=SCORES)
def test_letter_grade_monotonic(first, second):
    low, high = sorted((first, second))
    assert GRADE_ORDER.index(calc.letter_grade(low)) <= GRADE_ORDER.index(
        calc.letter_grade(high)
    )


@given(scores=SCORE_LISTS)
def test_gpa_in_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


@given(scores=SCORE_LISTS)
def test_gpa_invariant_under_reversal(scores):
    assert calc.gpa(scores) == calc.gpa(scores[::-1])


@given(
    gpa=st.floats(min_value=0, max_value=4),
    credits=st.integers(min_value=0, max_value=120),
)
def test_scholarship_zero_with_violation(gpa, credits):
    assert calc.scholarship(gpa, credits, has_violation=True) == 0


@given(fields=VALID_FIELDS)
def test_total_score_in_range(fields):
    assert 0 <= calc.total_score(**fields) <= 100


@pytest.mark.parametrize("field,side", INVALID_CASES)
@given(fields=VALID_FIELDS, data=st.data())
def test_total_score_rejects_out_of_range_field(field, side, fields, data):
    limit = SCORE_LIMITS[field]
    if side == "below":
        outside = st.integers(min_value=-1000, max_value=-1)
    else:
        outside = st.integers(min_value=limit + 1, max_value=limit + 1000)
    invalid_fields = {**fields, field: data.draw(outside, label=field)}
    with pytest.raises(ValueError):
        calc.total_score(**invalid_fields)


@pytest.mark.xfail(strict=True, reason="Lab scores above 40 can bypass validation")
@given(fields=VALID_FIELDS, lab=st.integers(min_value=41, max_value=1040))
@example(fields={"att": 0, "lab": 0, "quiz1": 0, "quiz2": 0, "exam": 0}, lab=41)
def test_total_score_rejects_lab_above_max(fields, lab):
    with pytest.raises(ValueError):
        calc.total_score(**{**fields, "lab": lab})
