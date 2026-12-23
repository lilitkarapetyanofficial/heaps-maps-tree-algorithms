# Homework 8
# Data Structures and Algorithms
# Lilit Karapetyan

# Problem 2 - Game of Nodes

from ds_collection import AbstractMap

class UnsortedSLLMap(AbstractMap):
    class Node:
        def __init__(self, entry, next_node=None):
            self.entry = entry
            self.next = next_node

    def __init__(self):
        self._head = None
        self._tail = None
        self._size = 0

    def __len__(self):
        return self._size

    def get(self, k):
        node = self._head

        while node is not None:
            if node.entry.key == k:
                return node.entry.value

            node = node.next

        return None

    def put(self, k, v):
        node = self._head

        while node is not None:
            if node.entry.key == k:
                return node.entry._set_value(v)

            node = node.next

        new = self.Node(self._MapEntry(k, v))

        if self._head is None:
            self._head = new
        else:
            self._tail.next = new

        self._tail = new
        self._size += 1
        return None

    def remove(self, k):
        previous = None
        node = self._head

        while node is not None:
            if node.entry.key == k:
                if previous is None:
                    self._head = node.next
                else:
                    previous.next = node.next

                if node is self._tail:
                    self._tail = previous

                self._size -= 1
                return node.entry.value

            previous = node
            node = node.next

        return None

    def entry_set(self):
        node = self._head

        while node is not None:
            yield node.entry
            node = node.next

m = UnsortedSLLMap()
m.put("a", 10)
m.put("b", 20)

print(m.get("a"))
print(m.put("a", 15))
print(list(m.key_set()))
print(list(m.values()))
print(m.remove("b"))
print(len(m))
print([(e.key, e.value) for e in m.entry_set()])

# Complexity:
# Empty check and length: O(1).
# Search, insert and remove: O(n) worst case.
# Reading all entries: O(n).
# Extra space per operation: O(1), map storage: O(n).