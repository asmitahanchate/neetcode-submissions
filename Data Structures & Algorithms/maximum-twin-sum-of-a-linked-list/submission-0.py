# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        result = []
        cur = head
        while cur:
            result.append(cur.val)
            cur = cur.next
        left, right = 0, len(result) -1
        maxRes = 0
        while left < right:
            maxRes = max(maxRes, result[left] +result[right])
            left += 1
            right -= 1
        return maxRes