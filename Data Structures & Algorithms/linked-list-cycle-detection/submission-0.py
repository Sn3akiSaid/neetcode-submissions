# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # Both pointers start at head
        slow = head
        fast = head

        # The fast pointer and its next node will reach null first
        # so we only run the loop while it hasn't seen the end of a cycle
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            # If a cycle is present slow and fast will overlap at some point
            if slow == fast:
                return True
        # Reached null -> no cycle
        return False