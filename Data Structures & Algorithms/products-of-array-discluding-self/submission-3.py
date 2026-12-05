class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Product of self postfix and prefix sums concept
        prefix = []
        pre = 1
        for i in range(1,len(nums)+1):
            prefix.append(pre)
            pre *= nums[i-1]
        postfix = []
        post = 1
        for i in range(len(nums) - 1, -1, -1):
            postfix.append(post)
            post *= nums[i]
        result = []
        postfix = postfix[::-1]
        for i, j in zip(prefix,postfix):
            result.append(i*j)
        return result
        # Time complexity - O(n)
        
        
