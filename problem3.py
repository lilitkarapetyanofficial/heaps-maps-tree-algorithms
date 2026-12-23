# Homework 8
# Data Structures and Algorithms
# Lilit Karapetyan

# Problem 3 - Gone With the Height

from ds_collection import AbstractMap, LinkedBinaryTree

def max_height_difference(root):
    if root is None:
        return 0

    heights = {}
    stack = [(root, False)]
    answer = 0

    while stack:
        node, visited = stack.pop()

        if node.element is None:
            heights[node] = 0

        elif visited:
            left_height = heights.get(node._left, 0)
            right_height = heights.get(node._right, 0)

            difference = abs(left_height - right_height)
            answer = max(answer, difference)

            heights[node] = 1 + max(left_height, right_height)

        else:
            stack.append((node, True))

            if node._right is not None:
                stack.append((node._right, False))

            if node._left is not None:
                stack.append((node._left, False))

    return answer

tree = LinkedBinaryTree()
root = tree.add_root(AbstractMap._MapEntry(10, 100))
left = tree.add_left(root, AbstractMap._MapEntry(5, 50))
leaf = tree.add_left(left, AbstractMap._MapEntry(2, 20))

tree.add_right(root, None)
tree.add_right(left, None)
tree.add_left(leaf, None)
tree.add_right(leaf, None)

print(max_height_difference(tree.root))
print(max_height_difference(None))

# Complexity:
# n includes the sentinel nodes.
# Each node takes constant work: O(n) total time.
# Heights and stack use O(n) extra space.