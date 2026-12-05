# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head.next

        # Slow travels twice as slow as fast
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            # Now slow is at the halfway mark
        second = slow.next
        prev = slow.next = None

        # Reverse the end portion of the linked list
        while second:
            temp = second.next
            second.next = prev
            prev = second
            second = temp

        first, second = head, prev
        while second:
            temp1, temp2 = first.next, second.next
            first.next = second
            second.next = temp1
            first, second = temp1, temp2
        
        