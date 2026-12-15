#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises(ValueError):
        calc_.gpa(scores=None)


@pytest.mark.xfail(strict=True)
def test_1():
    calc_.gpa(scores=["Сорил 0-10 хооронд", True])


def test_2():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=1622,
            lab={
                "Ирц 0-10 хооронд": 2425,
                "Лаб 0-40 хооронд": 1539.62,
                "Буруу оролт": False,
            },
            quiz1=2441,
            quiz2=b"\xde5\xa3\x9e\x11C\n\xb7\x1e\xbc\xcf\x12\x83",
            exam=-759,
        )


def test_3():
    var_19 = int
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1633,
            lab=var_19,
            quiz1=None,
            quiz2={"C": -1643.77, "Ирц 0-10 хооронд": -3925.91},
            exam=var_19,
        )


def test_4():
    var_18 = calc_.letter_grade(score=70)
    assert var_18 == "C"


def test_5():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-3801.2)


def test_6():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"5\x93\xc2")


def test_7():
    var_23 = calc_.scholarship(gpa_val=1, credits=False, has_violation=None)
    assert var_23 == 0
    var_61 = calc_.total_score(
        att=3.4, lab=var_23, quiz1=var_23, quiz2=var_23, exam=var_23
    )
    assert var_61 == pytest.approx(3.4, abs=0.01, rel=0.01)


def test_8():
    var_8 = calc_.gpa(scores={False})
    assert var_8 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores=False)


def test_9():
    var_23 = calc_.scholarship(
        gpa_val=False, credits=True, has_violation=complex(3575.618008, -2037.682379)
    )
    assert var_23 == 0


def test_10():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=1149.83, credits=(357,), has_violation=False)


def test_11():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=-668.81,
            quiz1=[],
            quiz2={
                "F": 2566,
                "Оноо 0-100 хооронд байх ёстой: ": 1286,
                '\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\n': -786,
            },
            exam=True,
        )


def test_12():
    var_0 = tuple
    with pytest.raises(ValueError):
        calc_.total_score(
            att=False, lab=1183.75, quiz1=5245.11, quiz2=-3801.2, exam=var_0
        )


def test_13():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"?\xa2\xb4\xbfV\xc0N\xf4\xb5\x80\x8ci")


def test_14():
    var_23 = calc_.scholarship(gpa_val=True, credits=True, has_violation=True)
    assert var_23 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-813,
            credits="Сорил 0-10 хооронд:Лаб 0-40 хооронд:Сорил 0-10 хооронд:Шалгалт 0-30 хооронд",
            has_violation=-1823.2,
        )


def test_15():
    var_23 = calc_.scholarship(gpa_val=1, credits=False, has_violation=None)
    assert var_23 == 0


def test_16():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"_W\x97\xb97\xd1\xc9\xce\xb9")


def test_17():
    var_23 = calc_.scholarship(gpa_val=1, credits=False, has_violation=None)
    assert var_23 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_23, lab=var_23, quiz1=1832.93, quiz2=var_23, exam=var_23
        )


def test_18():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=False,
            credits=-1460,
            has_violation=b"\xb240\xcf;\xe4\xe5\xb2\x021Z\xbe",
        )


def test_19():
    var_23 = calc_.scholarship(gpa_val=1, credits=False, has_violation=None)
    assert var_23 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=var_23,
            quiz1=-2574.77,
            quiz2=lambda *args, **kwargs: -858,
            exam=str,
        )


def test_20():
    var_23 = calc_.scholarship(gpa_val=1, credits=False, has_violation=None)
    assert var_23 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=var_23, quiz1=var_23, quiz2=2356, exam=-397)


def test_21():
    var_23 = False
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_23,
            lab=var_23,
            quiz1=var_23,
            quiz2=-608,
            exam=lambda *args, **kwargs: False,
        )


def test_22():
    var_23 = calc_.scholarship(gpa_val=1, credits=False, has_violation=None)
    assert var_23 == 0
    var_67 = calc_.scholarship(gpa_val=3.4, credits=var_23, has_violation=var_23)
    assert var_67 == 50


def test_23():
    var_23 = calc_.scholarship(gpa_val=1, credits=False, has_violation=None)
    assert var_23 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_23, lab=var_23, quiz1=var_23, quiz2=var_23, exam=-144.14
        )


def test_24():
    var_23 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_23, lab=var_23, quiz1=var_23, quiz2=var_23, exam=2530)


@pytest.mark.xfail(strict=True)
def test_25():
    var_23 = False
    var_157 = calc_.total_score(
        att=3.4, lab=var_23, quiz1=var_23, quiz2=var_23, exam=var_23
    )
    assert var_157 == pytest.approx(3.4, abs=0.01, rel=0.01)
    var_158 = calc_.scholarship(gpa_val=var_157, credits=1010.16, has_violation=set())
    assert var_158 == 70
    calc_.gpa(scores=var_158)
