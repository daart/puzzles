from python.trees.TreeNode import TreeNode

# [3] prev = 3
# [2] prev = 2
# [1] prev = 1

def flatten(root: TreeNode):
    if not root:
        return None

    prev = None

    def dfs(node):
        if not node:
            return
        
        nonlocal prev

        temp_right = node.right

        if prev != None:
            # cut the left child
            prev.left = None
            prev.right = node
        prev = node    

        dfs(node.left)
        dfs(temp_right)
    dfs(root)
    return None