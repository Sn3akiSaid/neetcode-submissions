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
            # Init a list for current level
            level = []
            # Go through each element in level
            for i in range(len(queue)):
                # Take out the last node in the queue, i.e. left to right
                node = queue.popleft()
                if node:
                    # Add the current node to the level
                    level.append(node.val)
                    # Add its kids to queue
                    queue.append(node.left)
                    queue.append(node.right)
            if level:
                # Take out the RIGHTmost element
                res.append(level.pop())
        return res