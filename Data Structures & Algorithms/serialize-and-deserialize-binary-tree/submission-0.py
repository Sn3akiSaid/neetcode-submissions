# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []
        
        def dfs(node):
            if not node:
                res.append("null")
                return
            # Append mutates the list, so don't need self.res
            res.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)

            
        coded = ",".join(res)
        return coded

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        # Split str into vals
        vals = data.split(",")
        # Global index
        self.i = 0

        def dfs():
            if vals[self.i] == "null":
                # This is assignment, so must be self.i
                self.i += 1
                return None

            # Initialize int convert to TreeNode object
            node = TreeNode(int(vals[self.i]))
            # Increase counter
            self.i += 1

            # Run dfs on left side first, and assign its return values to node.left
            node.left = dfs()
            # Run dfs on right side, and assign return vals to node.right
            node.right = dfs()
            return node

        # Outermost call creates root, which holds references to its children and so on
        return dfs()