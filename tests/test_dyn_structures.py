"""Unit tests for dynamic structures (subset)."""

from mini_math_toolkit.dyn_structures import BinarySearchTree, DynamicArray


def test_dynamic_array_append_and_pop() -> None:
    arr = DynamicArray[int]()
    arr.append(1)
    arr.append(2)
    assert arr[0] == 1
    assert arr[1] == 2
    assert arr.pop() == 2
    assert arr.pop() == 1


def test_binary_search_tree_basic() -> None:
    bst = BinarySearchTree[int]()
    for value in [5, 3, 7, 2, 4, 6, 8]:
        bst.insert(value)
    assert bst.search(4)
    assert not bst.search(10)
    assert bst.pop_min() == 2
    assert bst.pop_max() == 8
