from collections import deque
from typing import Optional


class Node:
    def __init__(
        self,
        val: int = 0,
        left: Optional["Node"] = None,
        right: Optional["Node"] = None,
        next: Optional["Node"] = None,
    ):
        self.val = val
        self.left = left
        self.right = right
        self.next = next


def connect(root: Optional[Node]) -> Optional[Node]:
    if root is None:
        return None

    queue = deque([root])
    while queue:
        prev = None

        for _ in range(len(queue)):
            visited = queue.popleft()

            if prev is not None:
                prev.next = visited
            prev = visited

            for child in (visited.left, visited.right):
                if child is not None:
                    queue.append(child)

        prev.next = None

    return root


if __name__ == "__main__":
    assert connect(None) is None
    print("OK: empty tree")

    single = Node(1)
    assert connect(single) is single
    assert single.next is None
    print("OK: 1 -> None")

    left = Node(2)
    right = Node(3)
    root = Node(1, left, right)
    assert connect(root) is root
    assert root.next is None
    assert left.next is right
    assert right.next is None
    print("OK: 1 -> None | 2 -> 3 -> None")

    four, five, six, seven = Node(4), Node(5), Node(6), Node(7)
    left = Node(2, four, five)
    right = Node(3, six, seven)
    root = Node(1, left, right)

    assert connect(root) is root
    assert root.next is None
    assert left.next is right
    assert right.next is None
    assert four.next is five
    assert five.next is six
    assert six.next is seven
    assert seven.next is None
    print("OK: 1 -> None | 2 -> 3 -> None | 4 -> 5 -> 6 -> 7 -> None")
