import pytest

from calc import gpa, letter_grade, scholarship, total_score


def test_letter_grade():
    assert letter_grade(95) == "A"
    assert letter_grade(85) == "B"
    assert letter_grade(75) == "C"
    assert letter_grade(65) == "D"
    assert letter_grade(55) == "F"
    with pytest.raises(ValueError):
        letter_grade(-1)
    with pytest.raises(ValueError):
        letter_grade(101)


def test_gpa():
    assert gpa([90, 80, 70]) == 3.0
    assert gpa([100, 95, 90]) == 4.0
    with pytest.raises(ValueError):
        gpa([])
    with pytest.raises(ValueError):
        gpa([101])


def test_scholarship():
    assert scholarship(3.8, 15, False) == 100
    assert scholarship(3.4, 12, False) == 70
    assert scholarship(3.0, 10, False) == 50
    assert scholarship(3.5, 15, True) == 0
    with pytest.raises(ValueError):
        scholarship(-1, 10, False)
    with pytest.raises(ValueError):
        scholarship(4.1, 10, False)
    with pytest.raises(ValueError):
        scholarship(3.8, -1, False)
    assert scholarship(3.8, 10, True) == 0


def test_total_score():
    assert total_score(10, 40, 10, 10, 30) == 100
    with pytest.raises(ValueError):
        total_score(-1, 40, 10, 10, 30)
    with pytest.raises(ValueError):
        total_score(10, -1, 10, 10, 30)
    with pytest.raises(ValueError):
        total_score(10, 40, -1, 10, 30)
    with pytest.raises(ValueError):
        total_score(10, 40, 10, -1, 30)
    with pytest.raises(ValueError):
        total_score(10, 40, 10, 10, -1)
