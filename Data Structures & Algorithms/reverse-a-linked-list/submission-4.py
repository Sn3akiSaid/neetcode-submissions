# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Iterative solution with pointers
        prev, curr = None, head

        while curr:
            # [1 -> 2 -> 3 -> None]
            # Store 2 in temp
            # Make original 2 point to prev = None
            # Change prev to point to 1 
            # Change the current to point to temp (2)
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        return prev