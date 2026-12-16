# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        groupPrev = dummy
        
        while True:
            kth = self.getKth(groupPrev, k)
            # Do nothing if current group hasn't got k nodes
            if not kth:
                break
            # Initialize first node of next group
            groupNext = kth.next

            # Set the prev and current (1st node in curr group) pointers
            prev, curr = kth.next, groupPrev.next

            # Reverse current group
            while curr != groupNext:
                # Store next
                tmp = curr.next
                # Change next to point to previous
                curr.next = prev
                # Set prev to point to current
                prev = curr
                # Change current to point to the original next node
                curr = tmp

            # Swap pointers

            # Start of reversed group (kth node)
            # Store the original node of this group
            tmp = groupPrev.next
            # Set next to point to kth node
            groupPrev.next = kth
            # Move groupPrev to end of reversesd group
            groupPrev = tmp
        return dummy.next


    def getKth(self, curr, k):
        """ Find kth node from current group's previous node"""
        while curr and k > 0:
            curr = curr.next
            k -= 1
        return curr