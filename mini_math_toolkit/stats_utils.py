"""Column-wise statistics for matrices.

The functions in this module operate on matrices represented as
``list[list[float]]`` and implement very small variants of standard
statistics used in introductory data analysis.
"""

from __future__ import annotations

from typing import List

Matrix = List[List[float]]


def _check_matrix(A: Matrix) -> None:
    if not A:
        raise ValueError("matrix must be non-empty")
    n_cols = len(A[0])
    if n_cols == 0:
        raise ValueError("matrix must have at least one column")
    for row in A:
        if len(row) != n_cols:
            raise ValueError("matrix has inconsistent row lengths")


def column_means(A: Matrix) -> List[float]:
    """Return a list of mean values for each column of ``A``."""

    _check_matrix(A)
    n_rows = len(A)
    n_cols = len(A[0])
    sums = [0.0 for _ in range(n_cols)]
    for row in A:
        for j in range(n_cols):
            sums[j] += row[j]
    means = [s / n_rows for s in sums]
    return means


def _column_sorted_values(A: Matrix, j: int) -> List[float]:
    col = [row[j] for row in A]
    col.sort()
    return col


def _median_of_sorted(values: List[float]) -> float:
    n = len(values)
    mid = n // 2
    if n % 2 == 1:
        return values[mid]
    return (values[mid - 1] + values[mid]) / 2.0


def _quartiles_of_sorted(values: List[float]) -> tuple[float, float, float]:
    """Return (Q1, median, Q3) of a *sorted* list of values.

    We use a simple definition: quartiles are medians of lower and upper
    halves.  For teaching purposes this is good enough.
    """

    n = len(values)
    if n == 0:
        raise ValueError("cannot compute quartiles of empty list")

    median = _median_of_sorted(values)

    mid = n // 2
    if n % 2 == 0:
        lower = values[:mid]
        upper = values[mid:]
    else:
        lower = values[:mid]
        upper = values[mid + 1 :]

    q1 = _median_of_sorted(lower) if lower else values[0]
    q3 = _median_of_sorted(upper) if upper else values[-1]
    return q1, median, q3


def five_number_summary_by_column(A: Matrix) -> Matrix:
    """Return a 5 x m matrix with min, Q1, median, Q3, max for each column.

    The result has rows in this order: [min, Q1, median, Q3, max].
    """

    _check_matrix(A)
    n_cols = len(A[0])
    result: Matrix = [[0.0 for _ in range(n_cols)] for _ in range(5)]
    for j in range(n_cols):
        sorted_col = _column_sorted_values(A, j)
        q1, med, q3 = _quartiles_of_sorted(sorted_col)
        result[0][j] = sorted_col[0]
        result[1][j] = q1
        result[2][j] = med
        result[3][j] = q3
        result[4][j] = sorted_col[-1]
    return result


def filter_rows_with_non_negative_mean(A: Matrix) -> Matrix:
    """Return a new matrix containing only rows with non-negative mean."""

    _check_matrix(A)
    result: Matrix = []
    for row in A:
        s = 0.0
        for value in row:
            s += value
        mean = s / len(row)
        if mean >= 0.0:
            result.append(list(row))
    return result


def filter_columns_with_non_negative_mean(A: Matrix) -> Matrix:
    """Return a matrix with only columns that have non-negative mean."""

    _check_matrix(A)
    means = column_means(A)
    keep_indices = [j for j, m in enumerate(means) if m >= 0.0]
    if not keep_indices:
        return [[] for _ in A]
    result: Matrix = []
    for row in A:
        new_row: List[float] = []
        for j in keep_indices:
            new_row.append(row[j])
        result.append(new_row)
    return result


def standardize_columns_in_place(A: Matrix) -> None:
    """Standardize each column in-place to mean 0 and standard deviation 1.

    The standard deviation is computed with the population formula::

        std = sqrt(sum((x_i - mean)**2) / n)

    Columns with zero standard deviation are left unchanged to avoid
    division by zero.
    """

    _check_matrix(A)
    n_rows = len(A)
    n_cols = len(A[0])

    means = column_means(A)

    # Compute standard deviations
    variances = [0.0 for _ in range(n_cols)]
    for row in A:
        for j in range(n_cols):
            diff = row[j] - means[j]
            variances[j] += diff * diff
    for j in range(n_cols):
        variances[j] /= n_rows

    # sqrt without importing math to keep it simple
    def _sqrt(x: float) -> float:
        if x <= 0.0:
            return 0.0
        guess = x
        for _ in range(20):
            guess = 0.5 * (guess + x / guess)
        return guess

    stds = [_sqrt(v) for v in variances]

    # Standardize in-place
    for i in range(n_rows):
        for j in range(n_cols):
            std = stds[j]
            if std == 0.0:
                continue
            A[i][j] = (A[i][j] - means[j]) / std


def sort_columns_by_mean(A: Matrix) -> Matrix:
    """Return a new matrix whose columns are sorted by their mean value."""

    _check_matrix(A)
    n_cols = len(A[0])
    means = column_means(A)
    indices = list(range(n_cols))
    # Simple insertion sort for teaching purposes
    for i in range(1, n_cols):
        key = indices[i]
        j = i - 1
        while j >= 0 and means[indices[j]] > means[key]:
            indices[j + 1] = indices[j]
            j -= 1
        indices[j + 1] = key

    result: Matrix = []
    for row in A:
        new_row: List[float] = []
        for j in indices:
            new_row.append(row[j])
        result.append(new_row)
    return result


__all__ = [
    "Matrix",
    "column_means",
    "five_number_summary_by_column",
    "filter_rows_with_non_negative_mean",
    "filter_columns_with_non_negative_mean",
    "standardize_columns_in_place",
    "sort_columns_by_mean",
]
