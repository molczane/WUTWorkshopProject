"""Utility functions for working with matrices.

All matrices are represented as ``list[list[float]]`` (or ``int``).
The goal of this module is educational: implementations are written
with simple explicit loops instead of clever tricks.
"""

from __future__ import annotations

from typing import List, Sequence


Matrix = List[List[float]]


def hilbert_matrix(n: int) -> Matrix:
    """Return the ``n x n`` Hilbert matrix.

    The Hilbert matrix has entries ``H[i][j] = 1 / (i + j + 1)`` for
    ``0 <= i, j < n``.
    """

    if n <= 0:
        raise ValueError("n must be positive")

    H: Matrix = []
    for i in range(n):
        row: List[float] = []
        for j in range(n):
            row.append(1.0 / (i + j + 1))
        H.append(row)
    return H


def trace(A: Matrix) -> float:
    """Return the trace of a square matrix ``A``.

    The trace is the sum of diagonal elements ``A[i][i]``.
    """

    n = len(A)
    if any(len(row) != n for row in A):
        raise ValueError("trace is defined only for square matrices")
    s = 0.0
    for i in range(n):
        s += A[i][i]
    return s


def is_symmetric(A: Matrix) -> bool:
    """Return ``True`` if ``A`` is a symmetric square matrix.

    ``A`` is symmetric when ``A[i][j] == A[j][i]`` for all indices.
    """

    n = len(A)
    if n == 0:
        return True
    if any(len(row) != n for row in A):
        return False
    for i in range(n):
        for j in range(i + 1, n):
            if A[i][j] != A[j][i]:
                return False
    return True


def diagonal(A: Matrix) -> List[float]:
    """Return the main diagonal of a square matrix as a list."""

    n = len(A)
    if any(len(row) != n for row in A):
        raise ValueError("diagonal is defined only for square matrices")
    d: List[float] = []
    for i in range(n):
        d.append(A[i][i])
    return d


def scalar_mul(A: Matrix, k: float) -> Matrix:
    """Return the matrix ``k * A`` (scalar multiplication).

    A new matrix is created; the input is not modified.
    """

    result: Matrix = []
    for row in A:
        new_row: List[float] = []
        for value in row:
            new_row.append(k * value)
        result.append(new_row)
    return result


def matmul(A: Matrix, B: Matrix) -> Matrix:
    """Return the matrix product ``A * B`` using nested loops.

    ``A`` is of shape ``n x m`` and ``B`` is ``m x p``.  The result is
    an ``n x p`` matrix.  A :class:`ValueError` is raised when the
    shapes are incompatible.
    """

    if not A or not B:
        raise ValueError("matrices must be non-empty")

    n = len(A)
    m = len(A[0])
    if any(len(row) != m for row in A):
        raise ValueError("matrix A has inconsistent row lengths")

    m2 = len(B)
    p = len(B[0])
    if any(len(row) != p for row in B):
        raise ValueError("matrix B has inconsistent row lengths")
    if m != m2:
        raise ValueError("inner dimensions do not match for matmul")

    C: Matrix = [[0.0 for _ in range(p)] for _ in range(n)]
    for i in range(n):
        for k in range(m):
            aik = A[i][k]
            for j in range(p):
                C[i][j] += aik * B[k][j]
    return C


def outer_product(x: Sequence[float], y: Sequence[float]) -> Matrix:
    """Return the outer product of two vectors ``x`` and ``y``.

    The result is the matrix ``A`` with entries ``A[i][j] = x[i] * y[j]``.
    """

    result: Matrix = []
    for xi in x:
        row: List[float] = []
        for yj in y:
            row.append(xi * yj)
        result.append(row)
    return result


def transpose(A: Matrix) -> Matrix:
    """Return the transpose of ``A``.

    If ``A`` is ``n x m``, then ``A^T`` is ``m x n``.
    """

    if not A:
        return []
    n_rows = len(A)
    n_cols = len(A[0])
    if any(len(row) != n_cols for row in A):
        raise ValueError("matrix has inconsistent row lengths")

    T: Matrix = []
    for j in range(n_cols):
        row: List[float] = []
        for i in range(n_rows):
            row.append(A[i][j])
        T.append(row)
    return T


def insert_row(A: Matrix, index: int, row: Sequence[float]) -> Matrix:
    """Return a new matrix where ``row`` is inserted at position ``index``.

    The original matrix is not modified.
    """

    n_cols = len(A[0]) if A else len(row)
    if len(row) != n_cols:
        raise ValueError("inserted row must have the same number of columns")

    result: Matrix = []
    for i in range(len(A) + 1):
        if i == index:
            result.append(list(row))
        if i < len(A):
            if len(A[i]) != n_cols:
                raise ValueError("matrix has inconsistent row lengths")
            result.append(list(A[i]))
    return result


def remove_row(A: Matrix, index: int) -> Matrix:
    """Return a new matrix with row at ``index`` removed."""

    if index < 0 or index >= len(A):
        raise IndexError("row index out of range")
    n_cols = len(A[0]) if A else 0
    result: Matrix = []
    for i, row in enumerate(A):
        if len(row) != n_cols:
            raise ValueError("matrix has inconsistent row lengths")
        if i != index:
            result.append(list(row))
    return result


def insert_col(A: Matrix, index: int, col: Sequence[float]) -> Matrix:
    """Return a new matrix where a column is inserted at ``index``.

    ``col`` must have the same length as the number of rows of ``A``.
    """

    if A and len(col) != len(A):
        raise ValueError("column length must match number of rows")

    if not A:
        # Create a column matrix
        return [[float(value)] for value in col]

    n_cols = len(A[0])
    result: Matrix = []
    for i, row in enumerate(A):
        if len(row) != n_cols:
            raise ValueError("matrix has inconsistent row lengths")
        new_row: List[float] = []
        for j in range(n_cols + 1):
            if j == index:
                new_row.append(float(col[i]))
            if j < n_cols:
                new_row.append(row[j])
        result.append(new_row)
    return result


def remove_col(A: Matrix, index: int) -> Matrix:
    """Return a new matrix with column at ``index`` removed."""

    if not A:
        return []
    n_cols = len(A[0])
    if index < 0 or index >= n_cols:
        raise IndexError("column index out of range")

    result: Matrix = []
    for row in A:
        if len(row) != n_cols:
            raise ValueError("matrix has inconsistent row lengths")
        new_row: List[float] = []
        for j, value in enumerate(row):
            if j != index:
                new_row.append(value)
        result.append(new_row)
    return result


def is_magic_square(A: Matrix) -> bool:
    """Return ``True`` if ``A`` is a *normal* magic square.

    A magic square must satisfy:

    * It is square ``n x n`` with ``n > 0``.
    * It contains integers from ``1`` to ``n*n`` each exactly once.
    * All rows, columns and the two main diagonals sum to the same value.
    """

    n = len(A)
    if n == 0:
        return False
    if any(len(row) != n for row in A):
        return False

    # Flatten and check that we have exactly numbers 1..n*n
    values: List[int] = []
    for row in A:
        for v in row:
            if not float(v).is_integer():
                return False
            values.append(int(v))

    expected = set(range(1, n * n + 1))
    if set(values) != expected:
        return False

    target_sum = sum(A[0])

    # Check rows
    for row in A:
        if sum(row) != target_sum:
            return False

    # Check columns
    for j in range(n):
        s = 0
        for i in range(n):
            s += A[i][j]
        if s != target_sum:
            return False

    # Main diagonal
    s_main = 0
    s_other = 0
    for i in range(n):
        s_main += A[i][i]
        s_other += A[i][n - 1 - i]
    if s_main != target_sum or s_other != target_sum:
        return False

    return True


__all__ = [
    "Matrix",
    "hilbert_matrix",
    "trace",
    "is_symmetric",
    "diagonal",
    "scalar_mul",
    "matmul",
    "outer_product",
    "transpose",
    "insert_row",
    "remove_row",
    "insert_col",
    "remove_col",
    "is_magic_square",
]
