class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # O(1) space so can't have a Counter 
        # The challenge is to not modify nums
        # How do we not have a set 
        # seen = set()
        # for n in nums:
        #     if n in seen:
        #         return n 
        #     seen.add(n)
        # Using fast and slow pointers
        # The constraints are that len = n + 1 while numbers are till n
        # So basically think of postions as pointers 
        # 1->3->4->2->2
        slow, fast = 0,0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        slow2 = 0
        while True:
            slow = nums[slow]
            slow2 = nums[slow2]
            if slow == slow2:
                return slow

