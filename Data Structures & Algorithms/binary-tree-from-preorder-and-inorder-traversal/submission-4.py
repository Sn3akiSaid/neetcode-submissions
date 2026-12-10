# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # Build hashmap of {value: index}
        indices = {val: idx for idx, val in enumerate(inorder)}

        # Global (hence .self) preorder index starting at 0
        self.pre_idx = 0
        def dfs(l, r):
            # Base case
            if l > r:
                return None

            # Root value from preorder
            root_val = preorder[self.pre_idx]
            # Increase the global preorder index by 1, i.e. new root
            self.pre_idx += 1
            # Set root to be a TreeNode object with root value
            root = TreeNode(root_val)
            # Find the middle in the inorder tree (where left and right subtrees split)
            mid = indices[root_val]
            # Recursively build each subtree
            root.left = dfs(l, mid - 1)
            root.right = dfs(mid + 1, r)
            return root

        # Start at the deepest left node
        return dfs(0, len(inorder) - 1)