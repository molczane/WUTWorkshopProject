"""Demo for dynamic data structures in :mod:`mini_math_toolkit.dyn_structures`."""

from __future__ import annotations

from mini_math_toolkit.dyn_structures import (
    BinarySearchTree,
    DynamicArray,
    DynamicCircularBuffer,
    DoublyLinkedList,
    SortedDoublyLinkedList,
)


def main() -> None:  # DEMO: add a bookmark on this function
    # DynamicArray demo
    arr = DynamicArray[int]()
    for i in range(5):
        arr.append(i)
    print("DynamicArray contents:", [arr[i] for i in range(len(arr))])

    # Circular buffer demo
    buf = DynamicCircularBuffer[int](capacity=4)
    buf.push_back(1)
    buf.push_back(2)
    buf.push_front(0)
    print("Circular buffer:", [buf[i] for i in range(len(buf))])

    # Doubly linked list demo
    dll = DoublyLinkedList[int]()
    dll.push_back(1)
    dll.push_front(0)
    dll.push_back(2)
    print("DoublyLinkedList:", list(dll))

    # Sorted doubly linked list demo
    sdll = SortedDoublyLinkedList[int]()
    sdll.insert(5)
    sdll.insert(3)
    sdll.insert(4)
    print("SortedDoublyLinkedList:", list(sdll))
    sdll.remove(4)
    print("After removing 4:", list(sdll))

    # Binary search tree demo
    bst = BinarySearchTree[int]()  # DEMO: use "Find Usages" on BinarySearchTree
    for value in [7, 3, 9, 1, 5]:
        bst.insert(value)
    print("Search 5:", bst.search(5))
    print("Min:", bst.pop_min())
    print("Max:", bst.pop_max())


if __name__ == "__main__":
    main()
