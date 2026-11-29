import unittest
from collections import deque

from bfs_iterative_solution import Solution, TreeNode


def make_tree(values: list[int | None]) -> TreeNode | None:
    if not values:
        return None

    root = TreeNode(values[0])
    parents = deque([root])
    remaining = iter(values[1:])
    while parents:
        parent = parents.popleft()
        for side in ("left", "right"):
            value = next(remaining, None)
            if value is not None:
                child = TreeNode(value)
                setattr(parent, side, child)
                parents.append(child)
    return root


def level_order(root: TreeNode | None) -> list[int | None]:
    values = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            values.append(None)
        else:
            values.append(node.val)
            queue.extend((node.left, node.right))
    while values and values[-1] is None:
        values.pop()
    return values


class MergeTreesTests(unittest.TestCase):
    def test_merge(self):
        cases = [
            ("leetcode_example_1", [1, 3, 2, 5], [2, 1, 3, None, 4, None, 7],
             [3, 4, 5, 5, 4, None, 7]),
            ("leetcode_example_2", [1], [1, 2], [2, 2]),
            ("both_empty", [], [], []),
            ("first_empty", [], [8, None, 9, 10], [8, None, 9, 10]),
            ("second_empty", [8, 9, None, None, 10], [], [8, 9, None, None, 10]),
            ("separate_subtrees", [1, 2, None, 3], [4, None, 5, 6],
             [5, 2, 5, 3, None, 6]),
            ("negative_and_zero_values", [0, -4, 0], [0, 4, -7], [0, 0, -7]),
            ("deep_overlap", [1, None, 2, None, 3, None, 4],
             [10, None, 20, None, 30, 40], [11, None, 22, None, 33, 40, 4]),
        ]
        for name, first, second, expected in cases:
            with self.subTest(case=name):
                result = Solution().mergeTrees(make_tree(first), make_tree(second))
                self.assertEqual(level_order(result), expected)


if __name__ == "__main__":
    unittest.main()
