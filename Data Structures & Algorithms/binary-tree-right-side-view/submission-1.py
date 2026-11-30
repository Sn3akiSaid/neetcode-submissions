# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        queue = deque([root])
        res = []
        while queue:
            level = []
            # Store current in node
            
            # If that node has a right node
            for i in range(len(queue)):
                node = queue.popleft()
                if node:
                    level.append(node.val)

                    queue.append(node.left)
                    queue.append(node.right)
            if level:
                res.append(level.pop())
        return res