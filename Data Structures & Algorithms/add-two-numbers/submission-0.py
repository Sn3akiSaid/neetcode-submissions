# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def add(self, l1: Optional[ListNode],l2: Optional[ListNode], carry: int) -> Optional[ListNode]:
        if not l1 and not l2 and carry == 0:
            return None
        # Store the current node values
        v1 = l1.val if l1 else 0
        v2 = l2.val if l2 else 0
        # divmod returns quotient and remainder
        # 9 + 9 = 18 / 10 => 1  to carry over and 8 remainder
        carry, val = divmod(v1 + v2 + carry, 10)

        # Recursively call the next node with the carry over quotient
        next_node = self.add(
            l1.next if l1 else 0,
            l2.next if l2 else 0,
            carry
        )
        # Return ListNode object with the remainder value and next_node
        return ListNode(val, next_node)
    
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        return self.add(l1,l2,0)