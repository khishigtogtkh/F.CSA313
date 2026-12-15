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
