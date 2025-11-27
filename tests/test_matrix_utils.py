"""Unit tests for matrix_utils module."""

from mini_math_toolkit.matrix_utils import Matrix, hilbert_matrix, is_magic_square, matmul


def test_hilbert_matrix_basic() -> None:
    H = hilbert_matrix(3)
    expected: Matrix = [
        [1.0, 1.0 / 2, 1.0 / 3],
        [1.0 / 2, 1.0 / 3, 1.0 / 4],
        [1.0 / 3, 1.0 / 4, 1.0 / 5],
    ]
    assert H == expected


def test_matmul_2x2() -> None:
    A: Matrix = [[1, 2], [3, 4]]
    B: Matrix = [[5, 6], [7, 8]]
    C = matmul(A, B)
    assert C == [[19, 22], [43, 50]]


def test_is_magic_square_true() -> None:
    magic3: Matrix = [
        [8, 1, 6],
        [3, 5, 7],
        [4, 9, 2],
    ]
    assert is_magic_square(magic3)


def test_is_magic_square_false() -> None:
    not_magic: Matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    assert not is_magic_square(not_magic)
