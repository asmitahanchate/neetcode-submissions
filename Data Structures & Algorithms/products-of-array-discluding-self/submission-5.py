class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # # Product of self postfix and prefix sums concept
        # prefix = []
        # pre = 1
        # for i in range(1,len(nums)+1):
        #     prefix.append(pre)
        #     pre *= nums[i-1]
        # postfix = []
        # post = 1
        # for i in range(len(nums) - 1, -1, -1):
        #     postfix.append(post)
        #     post *= nums[i]
        # result = []
        # postfix = postfix[::-1]
        # for i, j in zip(prefix,postfix):
        #     result.append(i*j)
        # return result
        # # Time complexity - O(n)
        
        
        # # To simplify this and do this all at once and not use extra memeory
        # result = [1] * (len(nums)) #Intialize it all with 1s
        # pre = 1

        # # Start computing prefix
        # for i in range(len(nums)):
        #     result[i] = pre
        #     pre *= nums[i]
        # post = 1
        # for i in range(len(nums)-1,-1,-1):
        #     #Go in reverse and directly multiply
        #     result[i] *= post
        #     post *= nums[i]
        # return result

        pre = 1
        res = []
        prefix = []
        for num in nums:
            prefix.append(pre)
            pre *= num
        post = 1
        postfix = []
        for num in reversed(nums):
            postfix.append(post)
            post *= num
        postfix = reversed(postfix)
        for i,j in zip(prefix,postfix):
            res.append(i*j)
        return res

        