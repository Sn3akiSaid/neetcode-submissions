# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        stack = []
        curr = root
        while stack or curr:
            while curr:
                # Add decreasing values to stack from left to right
                # by moving through leftmost branches
                stack.append(curr)
                curr = curr.left
            # Last value added (i.e. smallest value) will be popped
            # i.e. the next smallest value
            curr = stack.pop()
            # Decrease k by 1, as we are getting 1 closer to the k-th 
            # smallest element
            k -= 1
            # If k reaches 0, we've popped the k-th value
            # and return that node's value
            if k==0:
                return curr.val
            # If we haven't found it, move to the current smallest
            # value's right subtree
            curr = curr.right
                
