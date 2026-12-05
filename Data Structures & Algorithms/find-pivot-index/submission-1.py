class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefix, postfix = [],[]
        total = 0

        for i in range(len(nums)):
            total += nums[i]
            prefix.append(total)
        total = 0
        for i in range(len(nums)-1,-1,-1):
            total += nums[i]
            postfix.append(total)
        postfix.reverse()
        for i in range(len(nums)):
            if prefix[i] == postfix[i]:
                return i
        return -1
        