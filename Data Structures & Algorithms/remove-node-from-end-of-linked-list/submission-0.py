# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        left = dummy
        right = head

        # Move right until we are n nodes away from the left dummy node
        while n > 0:
            right = right.next
            n -= 1
            
        # Move both pointers together until right reaches the end
        while right:
            left = left.next
            right = right.next

        # When right reaches the end, left is at the node
        # right before the node which is to be removed 
        # So mutate the node next from left to the one after
        left.next = left.next.next

        # Return the linked list using the next node of the dummy
        # node, which is the head
        return dummy.next