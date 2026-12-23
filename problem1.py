# Homework 8
# Data Structures and Algorithms
# Lilit Karapetyan

# Problem 1 - Heap Club 

from ds_collection import UnsortedTableMap

def heapsort(entries):
    def downheap(p, size):
        while 2 * p + 1 < size:
            child = 2 * p + 1

            if child + 1 < size:
                if entries[child + 1].key > entries[child].key:
                    child += 1

            if entries[p].key >= entries[child].key:
                break

            entries[p], entries[child] = entries[child], entries[p]
            p = child

    n = len(entries)

    for p in range(n // 2 - 1, -1, -1):
        downheap(p, n)

    for end in range(n - 1, 0, -1):
        entries[0], entries[end] = entries[end], entries[0]
        downheap(0, end)

    return entries

m = UnsortedTableMap()
m.put("d", 4)
m.put("a", 1)
m.put("c", 3)

entries = list(m.entry_set())
heapsort(entries)
print([(e.key, e.value) for e in entries])

# Complexity:
# Build heap: O(n)
# Heapsort: O(n log n) time, O(1) extra space