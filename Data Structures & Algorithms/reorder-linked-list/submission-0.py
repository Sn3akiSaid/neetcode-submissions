# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        slow, fast = head, head.next
        # When fast ends, slow is at midpoint
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        # Second half of list starting at the next node after midpoint (slow pointer)
        second = slow.next
        # Set previous node to point to None - unlinking the original list at midpoint
        prev = slow.next = None

        # While the second half hasn't ended
        while second:
            # Store the second node from current as temp
            tmp = second.next
            # Make that original node point to None (in the first iteration) or the previous node
            second.next = prev
            # Update prev to point to current node
            prev = second
            # Move through list
            second = tmp
        
        # 1st original half and 2nd reversed half
        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next
            # Alternate
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2