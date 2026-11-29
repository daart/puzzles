from python.trees.TreeNode import TreeNode

def minDiffInBST(root: TreeNode | None) -> int:
        min_diff = float('inf')
        prev = None

        def dfs(node):
            if not node:
                return
            nonlocal min_diff, prev

            dfs(node.left)

            if prev != None:
                min_diff = min(min_diff, node.val - prev)

            prev = node.val

            dfs(node.right)


        dfs(root)

        return min_diff