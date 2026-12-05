# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head 
        temp = curr
        prev = None

        while curr:
            temp = curr.next  # Save the next node
            curr.next = prev  # Rverse the link
            prev = curr       # Get prev forward 
            curr = temp       # Get curr forward
        return prev

        