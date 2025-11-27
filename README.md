# mini_math_toolkit

Educational Python project with small utilities for matrices, basic
statistics, simple algebraic classes and classic dynamic data
structures.

The code is intentionally straightforward and uses only the Python
standard library.  It is designed to accompany PPPD-style exercises in
linear algebra and data structures and to serve as a playground for
demonstrating PyCharm features (navigation, refactoring, tests, and AI
assistance).

## Project layout

- `mini_math_toolkit/matrix_utils.py` – matrix helper functions
- `mini_math_toolkit/stats_utils.py` – column-wise statistics
- `mini_math_toolkit/algebra_oop.py` – algebra-related classes
- `mini_math_toolkit/dyn_structures.py` – dynamic data structures
- `mini_math_toolkit/examples/` – small demo scripts
- `tests/` – basic unit tests

## Running examples

From the project root (the directory containing this `README.md`), run
one of the examples with the `-m` flag::

    python -m mini_math_toolkit.examples.demo_matrices
    python -m mini_math_toolkit.examples.demo_oop
    python -m mini_math_toolkit.examples.demo_structures

These scripts contain inline comments such as
`# DEMO: use "Go to Declaration" on hilbert_matrix here` that can be
used during a live PyCharm demo.

## Running tests

The tests use only the standard :mod:`unittest`-style assertions via
`pytest` or `python -m pytest`.

From the project root, run::

    pytest

or::

    python -m pytest

PyCharm can also discover and run the tests from the *Run* tool window.
