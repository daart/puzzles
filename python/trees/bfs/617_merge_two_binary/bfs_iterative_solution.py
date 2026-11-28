from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def mergeTrees(
        self, root1: TreeNode | None, root2: TreeNode | None
    ) -> TreeNode | None:

        if not root1 :
            return root2
        if not root2:
            return root1

        merged = TreeNode(root2.val + root1.val)
        queue = deque([(root1, root2, merged)])

        while queue:
            node1, node2, merged_node = queue.popleft()
            left1, left2, right1, right2 = node1.left, node2.left, node1.right, node2.right

            if left1 and left2:
                left_child = TreeNode(left1.val + left2.val)
                merged_node.left = left_child
                queue.append(left1, left2, left_child)
            elif left1:
                merged_node.left = left1
            elif left2:
                merged_node.left = left2

            if right1 and right2:
                right_child = TreeNode(right1.val + right2.val)
                merged_node.right = right_child
                queue.append(right1, right2, right_child)

            elif right1:
                merged_node.right = right1
            elif right2:
                merged_node.right = right2


        return merged