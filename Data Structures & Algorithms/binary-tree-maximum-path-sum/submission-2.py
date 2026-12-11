# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = [root.val]

        def dfs(node):
            if not node:
                return 0

            leftMax = dfs(node.left) 
            rightMax = dfs(node.right)
            # Ensure neither is negative 
            leftMax = max(leftMax, 0)
            rightMax = max(rightMax, 0)


            # Compute WITH split
            res[0] = max(res[0], node.val + leftMax + rightMax)

            # Compute WITHOUT split
            # Only one split is allowed (above), at the max updated root node
            # This prevents splits within the recursive calls, so res[0] can 
            # remain split once with no further split branches
            return node.val + max(leftMax, rightMax)
        dfs(root)
        return res[0]