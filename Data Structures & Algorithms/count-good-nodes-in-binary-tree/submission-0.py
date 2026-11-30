# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, maxVal):
            # Base case, empty tree with no good nodes
            if not node:
                return 0
            # Initialize to 1 if its value is greater/equal to maxVal
            # otherwise to 0
            res = 1 if (node.val >= maxVal) else 0
            # Compare maxVal with current node value and update maxVal
            maxVal = max(node.val, maxVal)
            # Add result of recursive calls on branches to res
            res += dfs(node.left, maxVal)
            res += dfs(node.right, maxVal)
            return res
        # First call of root with its value, 
        # so node.val -> root.val and maxVal -> root.val
        # so res 1 because node.val = maxVal
        return dfs(root, root.val)
        