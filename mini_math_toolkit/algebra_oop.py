"""Basic algebra-related classes used for teaching OOP in Python.

The class and attribute names intentionally follow Polish terminology
often used in PPPD-style exercises (Ulamek, Data, Wektor3, Wielomian,
Macierz).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List, Tuple


def _gcd(a: int, b: int) -> int:
    while b != 0:
        a, b = b, a % b
    return abs(a)


@dataclass(frozen=True)
class Ulamek:
    """A rational number represented as a reduced fraction ``p / q``.

    The denominator is always positive and the fraction is stored in
    reduced form.  All arithmetic operations create new :class:`Ulamek`
    instances.
    """

    licznik: int
    mianownik: int

    def __post_init__(self) -> None:  # type: ignore[override]
        if self.mianownik == 0:
            raise ZeroDivisionError("denominator cannot be zero")
        sign = -1 if self.mianownik < 0 else 1
        num = self.licznik * sign
        den = abs(self.mianownik)
        g = _gcd(num, den)
        object.__setattr__(self, "licznik", num // g)
        object.__setattr__(self, "mianownik", den // g)

    # Arithmetic operators
    def __add__(self, other: "Ulamek") -> "Ulamek":
        return Ulamek(
            self.licznik * other.mianownik + other.licznik * self.mianownik,
            self.mianownik * other.mianownik,
        )

    def __sub__(self, other: "Ulamek") -> "Ulamek":
        return Ulamek(
            self.licznik * other.mianownik - other.licznik * self.mianownik,
            self.mianownik * other.mianownik,
        )

    def __mul__(self, other: "Ulamek") -> "Ulamek":
        return Ulamek(self.licznik * other.licznik, self.mianownik * other.mianownik)

    def __truediv__(self, other: "Ulamek") -> "Ulamek":
        if other.licznik == 0:
            raise ZeroDivisionError("division by zero fraction")
        return Ulamek(self.licznik * other.mianownik, self.mianownik * other.licznik)

    # Comparisons based on cross multiplication
    def _cmp_key(self) -> int:
        return self.licznik

    def __eq__(self, other: object) -> bool:  # type: ignore[override]
        if not isinstance(other, Ulamek):
            return NotImplemented
        return self.licznik == other.licznik and self.mianownik == other.mianownik

    def __lt__(self, other: "Ulamek") -> bool:
        return self.licznik * other.mianownik < other.licznik * self.mianownik

    def __le__(self, other: "Ulamek") -> bool:
        return self.licznik * other.mianownik <= other.licznik * self.mianownik

    def __repr__(self) -> str:  # pragma: no cover - cosmetic
        return f"Ulamek({self.licznik}, {self.mianownik})"


@dataclass
class Data:
    """Simple date representation with basic validation and arithmetic."""

    dzien: int
    miesiac: int
    rok: int

    def __post_init__(self) -> None:  # type: ignore[override]
        if not (1 <= self.miesiac <= 12):
            raise ValueError("invalid month")
        if self.dzien < 1 or self.dzien > self._days_in_month(self.miesiac, self.rok):
            raise ValueError("invalid day for given month/year")

    @staticmethod
    def _is_leap_year(year: int) -> bool:
        return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

    @classmethod
    def _days_in_month(cls, month: int, year: int) -> int:
        if month in {1, 3, 5, 7, 8, 10, 12}:
            return 31
        if month in {4, 6, 9, 11}:
            return 30
        # February
        return 29 if cls._is_leap_year(year) else 28

    def add_days(self, days: int) -> "Data":
        """Return a new :class:`Data` offset by ``days`` days."""

        d, m, y = self.dzien, self.miesiac, self.rok
        step = 1 if days >= 0 else -1
        for _ in range(abs(days)):
            d += step
            if step == 1 and d > self._days_in_month(m, y):
                d = 1
                m += 1
                if m > 12:
                    m = 1
                    y += 1
            elif step == -1 and d < 1:
                m -= 1
                if m < 1:
                    m = 12
                    y -= 1
                d = self._days_in_month(m, y)
        return Data(d, m, y)

    def add_months(self, months: int) -> "Data":
        """Return a new :class:`Data` offset by ``months`` months.

        The day is clamped to the last valid day of the target month.
        """

        total_months = self.miesiac - 1 + months
        new_year = self.rok + total_months // 12
        new_month = total_months % 12 + 1
        max_day = self._days_in_month(new_month, new_year)
        new_day = min(self.dzien, max_day)
        return Data(new_day, new_month, new_year)

    def add_years(self, years: int) -> "Data":
        """Return a new :class:`Data` offset by ``years`` years."""

        new_year = self.rok + years
        max_day = self._days_in_month(self.miesiac, new_year)
        new_day = min(self.dzien, max_day)
        return Data(new_day, self.miesiac, new_year)


@dataclass
class Wektor3:
    """3D vector supporting basic arithmetic operations."""

    x: float
    y: float
    z: float

    def __add__(self, other: "Wektor3") -> "Wektor3":
        return Wektor3(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other: "Wektor3") -> "Wektor3":
        return Wektor3(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, scalar: float) -> "Wektor3":
        return Wektor3(self.x * scalar, self.y * scalar, self.z * scalar)

    __rmul__ = __mul__

    def to_tuple(self) -> Tuple[float, float, float]:
        return self.x, self.y, self.z

    def __eq__(self, other: object) -> bool:  # type: ignore[override]
        if not isinstance(other, Wektor3):
            return NotImplemented
        return self.x == other.x and self.y == other.y and self.z == other.z


class Wielomian:
    """Polynomial with coefficients stored in a list.

    Coefficients are given from lowest to highest degree, e.g.::

        Wielomian([2, 3, 1])  # 2 + 3x + 1x^2

    The :py:meth:`__call__` method evaluates the polynomial using
    Horner's scheme.
    """

    def __init__(self, wspolczynniki: Iterable[float]):
        self.wspolczynniki: List[float] = list(wspolczynniki)

    def __call__(self, x: float) -> float:
        value = 0.0
        # Horner's scheme: ((((a_n)x + a_{n-1})x + ...) + a_0)
        for coeff in reversed(self.wspolczynniki):
            value = value * x + coeff
        return value

    def degree(self) -> int:
        return max(0, len(self.wspolczynniki) - 1)


class Macierz:
    """Matrix storing values in a flat list in row-major order.

    Access is provided via ``__getitem__`` and ``__setitem__`` using a
    pair of indices ``(row, col)``.
    """

    def __init__(self, n_rows: int, n_cols: int, initial: float = 0.0):
        if n_rows <= 0 or n_cols <= 0:
            raise ValueError("matrix dimensions must be positive")
        self.n_rows = n_rows
        self.n_cols = n_cols
        self._data: List[float] = [initial for _ in range(n_rows * n_cols)]

    def _index(self, row: int, col: int) -> int:
        if not (0 <= row < self.n_rows and 0 <= col < self.n_cols):
            raise IndexError("matrix index out of range")
        return row * self.n_cols + col

    def __getitem__(self, key: tuple[int, int]) -> float:
        row, col = key
        return self._data[self._index(row, col)]

    def __setitem__(self, key: tuple[int, int], value: float) -> None:
        row, col = key
        self._data[self._index(row, col)] = value

    def to_nested_lists(self) -> List[List[float]]:
        """Return a list-of-lists representation of the matrix."""

        result: List[List[float]] = []
        for i in range(self.n_rows):
            row: List[float] = []
            for j in range(self.n_cols):
                row.append(self[i, j])
            result.append(row)
        return result


__all__ = [
    "Ulamek",
    "Data",
    "Wektor3",
    "Wielomian",
    "Macierz",
]
