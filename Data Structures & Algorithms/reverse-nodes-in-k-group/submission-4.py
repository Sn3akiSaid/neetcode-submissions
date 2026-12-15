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
            while curr != groupNext:
                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp

            # Swap pointers
            tmp = groupPrev.next
            groupPrev.next = kth
            groupPrev = tmp
        return dummy.next


    def getKth(self, curr, k):
        """ Find kth node from current group's previous node"""
        while curr and k > 0:
            curr = curr.next
            k -= 1
        return curr