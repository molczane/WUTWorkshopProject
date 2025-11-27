"""Small demo showing how to use matrix-related utilities.

Run this file directly or via ``python -m mini_math_toolkit.examples.demo_matrices``.
"""

from __future__ import annotations

from mini_math_toolkit.matrix_utils import (
    Matrix,
    hilbert_matrix,
    is_magic_square,
    matmul,
    trace,
)
from mini_math_toolkit.stats_utils import column_means, five_number_summary_by_column


def main() -> None:  # DEMO: add a bookmark on this function
    # DEMO: use "Go to Declaration" on hilbert_matrix here
    H: Matrix = hilbert_matrix(3)
    print("Hilbert matrix H (3x3):")
    for row in H:
        print(row)

    print("trace(H) =", trace(H))

    means = column_means(H)
    print("Column means of H:", means)

    summary = five_number_summary_by_column(H)
    print("Five number summary (rows: min, Q1, median, Q3, max):")
    for row in summary:
        print(row)

    # Simple magic square example
    magic3 = [
        [8, 1, 6],
        [3, 5, 7],
        [4, 9, 2],
    ]
    print("Is magic3 a magic square?", is_magic_square(magic3))

    # Matrix multiplication demo
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]
    C = matmul(A, B)
    print("A * B =")
    for row in C:
        print(row)


if __name__ == "__main__":
    main()
