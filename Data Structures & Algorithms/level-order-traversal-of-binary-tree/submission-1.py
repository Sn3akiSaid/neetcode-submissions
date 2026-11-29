# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        queue = deque([root])
        res = []
        while queue:
            level = []
            # The length of the queue is the number of nodes of the level
            # At the start this will be 1 node then 2, then 4 and so on
            for i in range(len(queue)):
                # Pop the leftmost node in this level
                node = queue.popleft()
                if node:
                    # Add its value to the current level
                    level.append(node.val)
                    # Add its children to the queue
                    # Left to right
                    queue.append(node.left)
                    queue.append(node.right)
            if level:
                # Add the current level to final list
                res.append(level)
        return res