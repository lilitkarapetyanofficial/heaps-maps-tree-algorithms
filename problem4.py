# Homework 8
# Data Structures and Algorithms
# Lilit Karapetyan

# Problem 4 - The Silence of the Leaves

from ds_collection import AbstractSortedMap, LinkedBinaryTree

class TreeMapPure(AbstractSortedMap):
    def __init__(self):
        self._tree = LinkedBinaryTree()

    def __len__(self):
        return len(self._tree)

    def _subtree_search(self, p, k):
        while p is not None:
            if k == p.element.key:
                return p

            if k < p.element.key:
                child = self._tree.left(p)
            else:
                child = self._tree.right(p)

            if child is None:
                return p

            p = child

        return None

    def _tree_min(self, p):
        while self._tree.left(p) is not None:
            p = self._tree.left(p)

        return p

    def _tree_max(self, p):
        while self._tree.right(p) is not None:
            p = self._tree.right(p)

        return p

    def get(self, k):
        p = self._subtree_search(self._tree.root, k)

        if p is None or p.element.key != k:
            return None

        return p.element.value

    def put(self, k, v):
        self._check_key(k)

        if self.is_empty:
            self._tree.add_root(self._MapEntry(k, v))
            return None

        p = self._subtree_search(self._tree.root, k)

        if p.element.key == k:
            return p.element._set_value(v)

        entry = self._MapEntry(k, v)

        if k < p.element.key:
            self._tree.add_left(p, entry)
        else:
            self._tree.add_right(p, entry)

        return None

    def remove(self, k):
        p = self._subtree_search(self._tree.root, k)

        if p is None or p.element.key != k:
            return None

        old_value = p.element.value

        left = self._tree.left(p)
        right = self._tree.right(p)

        if left is not None and right is not None:
            successor = self._tree_min(right)
            self._tree.set(p, successor.element)
            p = successor

        self._tree.remove(p)
        return old_value

    def entry_set(self):
        stack = []
        p = self._tree.root

        while p is not None or stack:
            while p is not None:
                stack.append(p)
                p = self._tree.left(p)

            p = stack.pop()
            yield p.element

            p = self._tree.right(p)

    @property
    def first_entry(self):
        if self.is_empty:
            return None

        return self._tree_min(self._tree.root).element

    @property
    def last_entry(self):
        if self.is_empty:
            return None

        return self._tree_max(self._tree.root).element

    def ceiling_entry(self, k):
        p = self._tree.root
        best = None

        while p is not None:
            if k == p.element.key:
                return p.element

            if k < p.element.key:
                best = p.element
                p = self._tree.left(p)
            else:
                p = self._tree.right(p)

        return best

    def floor_entry(self, k):
        p = self._tree.root
        best = None

        while p is not None:
            if k == p.element.key:
                return p.element

            if k > p.element.key:
                best = p.element
                p = self._tree.right(p)
            else:
                p = self._tree.left(p)

        return best

    def higher_entry(self, k):
        p = self._tree.root
        best = None

        while p is not None:
            if p.element.key > k:
                best = p.element
                p = self._tree.left(p)
            else:
                p = self._tree.right(p)

        return best

    def lower_entry(self, k):
        p = self._tree.root
        best = None

        while p is not None:
            if p.element.key < k:
                best = p.element
                p = self._tree.right(p)
            else:
                p = self._tree.left(p)

        return best

    def sub_map(self, from_key, to_key):
        stack = []
        p = self._tree.root

        while p is not None or stack:
            while p is not None:
                if p.element.key < from_key:
                    p = self._tree.right(p)
                else:
                    stack.append(p)
                    p = self._tree.left(p)

            if not stack:
                break

            p = stack.pop()

            if to_key is not None and p.element.key >= to_key:
                break

            yield p.element
            p = self._tree.right(p)

m = TreeMapPure()
m.put(10, "a")
m.put(5, "b")
m.put(20, "c")

print(m.get(10))
print(m.put(10, "d"))
print(list(m.key_set()))
print(list(m.values()))
print(m.first_entry.key, m.last_entry.key)
print(m.ceiling_entry(6).key)
print(m.floor_entry(6).key)
print(m.higher_entry(10).key)
print(m.lower_entry(10).key)
print([e.key for e in m.sub_map(5, 20)])
print(m.remove(10))
print([(e.key, e.value) for e in m.entry_set()])
print(len(m))

# n = entries, h = tree height, r = returned range entries.

# Complexity:
# Empty check and length: O(1).
# Search, insert, remove and boundary queries: O(h + 1).
# Reading all entries: O(n).
# Reading a range: O(h + r + 1).
# Search and updates use O(1) extra space.
# Traversals use O(h + 1) extra space.
# Map storage: O(n). In the worst case, h is O(n).