"""Demo for classes defined in :mod:`mini_math_toolkit.algebra_oop`."""

from __future__ import annotations

from mini_math_toolkit.algebra_oop import Data, Macierz, Ulamek, Wektor3, Wielomian


def main() -> None:  # DEMO: add a bookmark on this function
    # DEMO: use "Find Usages" on Ulamek
    a = Ulamek(1, 3)
    b = Ulamek(1, 6)
    print("a =", a, ", b =", b)
    print("a + b =", a + b)
    print("a * b =", a * b)

    # Simple date arithmetic
    today = Data(27, 11, 2025)
    print("today:", today)
    print("today + 10 days:", today.add_days(10))

    # 3D vectors
    v1 = Wektor3(1.0, 0.0, 0.0)
    v2 = Wektor3(0.0, 1.0, 0.0)
    v3 = v1 + v2
    print("v1 + v2 =", v3.to_tuple())

    # Polynomial evaluation using Horner's scheme
    w = Wielomian([2, 0, 1])  # x^2 + 2
    print("w(3) =", w(3))

    # Matrix class demo
    M = Macierz(2, 2)
    M[0, 0] = 1
    M[0, 1] = 2
    M[1, 0] = 3
    M[1, 1] = 4
    print("Macierz as nested lists:", M.to_nested_lists())


if __name__ == "__main__":
    main()
