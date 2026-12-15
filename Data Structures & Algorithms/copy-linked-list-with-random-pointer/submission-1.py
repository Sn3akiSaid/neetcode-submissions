"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # Hashmap to map original list to copy
        oldToCopy = {None : None}

        cur = head
        # On first pass copy only the node values
        while cur:
            # Deep copy of the node
            copy = Node(cur.val)
            # Map cur node to copy that was just created
            oldToCopy[cur] = copy
            # Update pointer until it reaches null
            cur = cur.next

        cur = head
        while cur:
            # oldToCopy[(old=)cur] gives the copy node
            copy = oldToCopy[cur]
            # Find the next and random nodes from current in the map
            # to map us to the copy of cur.next

            # Initial {None : None} deals with the cur.next -> null edge case
            copy.next = oldToCopy[cur.next]
            copy.random = oldToCopy[cur.random]
            cur = cur.next

        return oldToCopy[head]