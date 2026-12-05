# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy
        carry = 0

        while l1 or l2 or carry: # Not to forget in case 7+8 is 15 and carry of 1 remains
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0

            # New digit 
            val = v1 + v2 + carry
            carry = val //10  # e.g., 15//10 =  1
            val = val % 10 #15%10
            curr.next = ListNode(val)

            # Updating pointers 
            curr = curr.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

        return dummy.next


        