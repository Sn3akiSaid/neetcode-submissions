# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None

        # Store the head
        newHead = head
        # If there is a next node
        if head.next:
            # Set the newHead to a recursive call with the next node
            # This way newHead will keep updating itself until it reaches
            # the tail node
            newHead = self.reverseList(head.next)
            # Set the next node to the head
            # so it points back to current node
            head.next.next = head
        # Finish the reversal and avoid cycles
        head.next = None
        return newHead