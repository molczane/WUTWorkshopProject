"""Simple dynamic data structures implemented from scratch.

The goal is to provide small, readable implementations rather than
optimal performance.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, Iterable, Iterator, Optional, TypeVar


T = TypeVar("T")


class DynamicArray(Generic[T]):
    """A very small dynamic array similar to Python's list.

    Internally it uses a plain Python list as the storage, but exposes a
    limited set of methods so that students can reason about its
    behaviour.
    """

    def __init__(self, initial: Optional[Iterable[T]] = None):
        self._data = list(initial) if initial is not None else []

    def __len__(self) -> int:
        return len(self._data)

    def __getitem__(self, index: int) -> T:
        return self._data[index]

    def __setitem__(self, index: int, value: T) -> None:
        self._data[index] = value

    def append(self, value: T) -> None:
        self._data.append(value)

    def pop(self) -> T:
        if not self._data:
            raise IndexError("pop from empty DynamicArray")
        return self._data.pop()


class DynamicCircularBuffer(Generic[T]):
    """Fixed-capacity circular buffer supporting pushes at both ends."""

    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._data: list[Optional[T]] = [None] * capacity
        self._head = 0
        self._size = 0

    def _index(self, logical_index: int) -> int:
        return (self._head + logical_index) % len(self._data)

    def __len__(self) -> int:
        return self._size

    def __getitem__(self, index: int) -> T:
        if not (0 <= index < self._size):
            raise IndexError("index out of range")
        stored = self._data[self._index(index)]
        assert stored is not None
        return stored

    def __setitem__(self, index: int, value: T) -> None:
        if not (0 <= index < self._size):
            raise IndexError("index out of range")
        self._data[self._index(index)] = value

    def _grow_if_needed(self) -> None:
        if self._size < len(self._data):
            return
        old = [self[i] for i in range(self._size)]
        self._data = [None] * (len(self._data) * 2)
        self._head = 0
        for i, value in enumerate(old):
            self._data[i] = value

    def push_back(self, value: T) -> None:
        self._grow_if_needed()
        idx = self._index(self._size)
        self._data[idx] = value
        self._size += 1

    def push_front(self, value: T) -> None:
        self._grow_if_needed()
        self._head = (self._head - 1) % len(self._data)
        self._data[self._head] = value
        self._size += 1

    def pop_back(self) -> T:
        if self._size == 0:
            raise IndexError("pop_back from empty buffer")
        idx = self._index(self._size - 1)
        value = self._data[idx]
        self._data[idx] = None
        self._size -= 1
        assert value is not None
        return value

    def pop_front(self) -> T:
        if self._size == 0:
            raise IndexError("pop_front from empty buffer")
        value = self._data[self._head]
        self._data[self._head] = None
        self._head = (self._head + 1) % len(self._data)
        self._size -= 1
        assert value is not None
        return value


@dataclass
class _Node(Generic[T]):
    value: T
    prev: Optional["_Node[T]"] = None
    next: Optional["_Node[T]"] = None


class DoublyLinkedList(Generic[T]):
    """Doubly linked list with push/pop at both ends."""

    def __init__(self) -> None:
        self._head: Optional[_Node[T]] = None
        self._tail: Optional[_Node[T]] = None

    def push_front(self, value: T) -> None:
        node = _Node(value=value, next=self._head)
        if self._head is not None:
            self._head.prev = node
        else:
            self._tail = node
        self._head = node

    def push_back(self, value: T) -> None:
        node = _Node(value=value, prev=self._tail)
        if self._tail is not None:
            self._tail.next = node
        else:
            self._head = node
        self._tail = node

    def pop_front(self) -> T:
        if self._head is None:
            raise IndexError("pop_front from empty list")
        node = self._head
        self._head = node.next
        if self._head is not None:
            self._head.prev = None
        else:
            self._tail = None
        return node.value

    def pop_back(self) -> T:
        if self._tail is None:
            raise IndexError("pop_back from empty list")
        node = self._tail
        self._tail = node.prev
        if self._tail is not None:
            self._tail.next = None
        else:
            self._head = None
        return node.value

    def __iter__(self) -> Iterator[T]:
        current = self._head
        while current is not None:
            yield current.value
            current = current.next


class SortedDoublyLinkedList(DoublyLinkedList[T]):
    """Doubly linked list that keeps its elements in sorted order."""

    def insert(self, value: T) -> None:
        node = _Node(value=value)
        if self._head is None:
            self._head = self._tail = node
            return

        current = self._head
        while current is not None and current.value <= value:  # type: ignore[operator]
            prev = current
            current = current.next

        if current is self._head and value < self._head.value:  # type: ignore[operator]
            node.next = self._head
            self._head.prev = node
            self._head = node
        elif current is None:
            assert self._tail is not None
            self._tail.next = node
            node.prev = self._tail
            self._tail = node
        else:
            prev = current.prev
            assert prev is not None
            prev.next = node
            node.prev = prev
            node.next = current
            current.prev = node

    def remove(self, value: T) -> bool:
        current = self._head
        while current is not None:
            if current.value == value:
                if current.prev is not None:
                    current.prev.next = current.next
                else:
                    self._head = current.next
                if current.next is not None:
                    current.next.prev = current.prev
                else:
                    self._tail = current.prev
                return True
            current = current.next
        return False


class BinarySearchTree(Generic[T]):
    """Binary search tree with insert, search and delete operations."""

    @dataclass
    class _Node(Generic[T]):
        value: T
        left: Optional["BinarySearchTree._Node[T]"] = None
        right: Optional["BinarySearchTree._Node[T]"] = None

    def __init__(self) -> None:
        self._root: Optional[BinarySearchTree._Node[T]] = None

    def insert(self, value: T) -> None:
        if self._root is None:
            self._root = BinarySearchTree._Node(value)
            return
        node = self._root
        while True:
            if value < node.value:  # type: ignore[operator]
                if node.left is None:
                    node.left = BinarySearchTree._Node(value)
                    return
                node = node.left
            elif value > node.value:  # type: ignore[operator]
                if node.right is None:
                    node.right = BinarySearchTree._Node(value)
                    return
                node = node.right
            else:
                # ignore duplicates
                return

    def search(self, value: T) -> bool:
        node = self._root
        while node is not None:
            if value < node.value:  # type: ignore[operator]
                node = node.left
            elif value > node.value:  # type: ignore[operator]
                node = node.right
            else:
                return True
        return False

    def _delete_node(self, node: Optional["BinarySearchTree._Node[T]"], value: T) -> Optional["BinarySearchTree._Node[T]"]:
        if node is None:
            return None
        if value < node.value:  # type: ignore[operator]
            node.left = self._delete_node(node.left, value)
        elif value > node.value:  # type: ignore[operator]
            node.right = self._delete_node(node.right, value)
        else:
            # Node with only one child or no child
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            # Node with two children: replace with inorder successor
            successor = node.right
            while successor.left is not None:
                successor = successor.left
            node.value = successor.value
            node.right = self._delete_node(node.right, successor.value)
        return node

    def delete(self, value: T) -> None:
        self._root = self._delete_node(self._root, value)

    def _pop_extreme(self, find_min: bool) -> T:
        if self._root is None:
            raise IndexError("pop from empty tree")
        parent: Optional[BinarySearchTree._Node[T]] = None
        node = self._root
        while (node.left if find_min else node.right) is not None:
            parent = node
            node = node.left if find_min else node.right  # type: ignore[assignment]
        value = node.value
        if parent is None:
            # removing the root
            self._root = node.right if find_min else node.left
        else:
            if find_min:
                parent.left = node.right
            else:
                parent.right = node.left
        return value

    def pop_min(self) -> T:
        return self._pop_extreme(find_min=True)

    def pop_max(self) -> T:
        return self._pop_extreme(find_min=False)


__all__ = [
    "DynamicArray",
    "DynamicCircularBuffer",
    "DoublyLinkedList",
    "SortedDoublyLinkedList",
    "BinarySearchTree",
]
