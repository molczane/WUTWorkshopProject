"""Unit tests for Ulamek and Wielomian."""

from mini_math_toolkit.algebra_oop import Ulamek, Wielomian


def test_ulamek_reduction_and_sign() -> None:
    u = Ulamek(2, 4)
    assert u.licznik == 1 and u.mianownik == 2

    v = Ulamek(-1, -2)
    assert v.licznik == 1 and v.mianownik == 2

    w = Ulamek(1, -2)
    assert w.licznik == -1 and w.mianownik == 2


def test_ulamek_arithmetic() -> None:
    a = Ulamek(1, 3)
    b = Ulamek(1, 6)
    assert a + b == Ulamek(1, 2)
    assert a - b == Ulamek(1, 6)
    assert a * b == Ulamek(1, 18)
    assert a / b == Ulamek(2, 1)


def test_wielomian_horner() -> None:
    w = Wielomian([2, 0, 1])  # x^2 + 2
    assert w(0) == 2
    assert w(1) == 3
    assert w(2) == 6
