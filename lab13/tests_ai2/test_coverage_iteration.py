import pytest

from calc import total_score


@pytest.mark.xfail(strict=True, reason="Lab scores above 40 can bypass validation")
def test_total_score_rejects_lab_score_of_50():
    with pytest.raises(ValueError):
        total_score(10, 50, 10, 10, 30)
