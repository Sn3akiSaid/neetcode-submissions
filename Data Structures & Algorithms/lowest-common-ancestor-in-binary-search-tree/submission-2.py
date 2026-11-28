# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    # RECURSIVE
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if not root or not p or not q:
            return None
        # If the largest of the two is smaller than root
        # must move the whole root to the next left value
        # - the smallest will also be smaller and to the right
        if (max(p.val, q.val) < root.val):
            return self.lowestCommonAncestor(root.left, p, q)
        # If the smallest of the two is larger than root
        # move right - the largest will be bigger also
        elif (min(p.val, q.val) > root.val):
            return self.lowestCommonAncestor(root.right, p, q)
        # Remaining cases imply that we are already at LCA
        else:
            return root