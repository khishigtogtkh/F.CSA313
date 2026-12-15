import pytest

from calc import gpa, letter_grade, scholarship, total_score


@pytest.mark.parametrize(
    ("credits", "expected"),
    [(11, 50), (12, 70)],
)
def test_maximum_gpa_still_requires_credits_for_higher_awards(credits, expected):
    assert scholarship(4.0, credits, False) == expected


def test_fractional_component_totals_straddle_a_grade_cutoff():
    below_cutoff = total_score(10, 35.99, 8, 8, 28)
    at_cutoff = total_score(10, 36, 8, 8, 28)

    assert below_cutoff == pytest.approx(89.99)
    assert at_cutoff == 90
    assert letter_grade(below_cutoff) == "B"
    assert letter_grade(at_cutoff) == "A"
    assert gpa([below_cutoff, at_cutoff]) == pytest.approx(3.5)
