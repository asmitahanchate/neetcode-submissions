class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # result = []
        # numss = sorted(nums)

        # for idx in range(len(numss)):
        #     if idx > 0 and numss[idx] == numss[idx - 1]:
        #         continue 
        #     left = idx + 1
        #     right = len(nums) - 1 
        #     while left < right:
        #         if numss[idx] + numss[left] + numss[right] == 0:
        #             result.append([numss[idx], numss[left], numss[right]])
        #             left += 1
        #             right -= 1
        #             # Skipping duplicates and moving both pointers
        #             while left < right and numss[left] == numss[left - 1]:
        #                 left += 1
        #             while left < right and numss[right] == numss[right + 1]:
        #                 right -= 1
        #         elif numss[idx] + numss[left] + numss[right] < 0:
        #             left += 1
        #         elif numss[idx] + numss[left] + numss[right] > 0:
        #             right -= 1
        # return result

        #Time complexity - O(n^2)
        # Space complexity - O(n)

        # Instead of making it so complicated, use a set for duplicates
        nums = sorted(nums)
        res = set()
        for i in range(len(nums)):
            if i > 0 and nums[i-1] == nums[i]:
                continue
            left, right = i+1, len(nums)- 1
            while left < right:
                total = nums[left] + nums[right] + nums[i]
                if total > 0:
                    right -=1
                elif total < 0:
                    left += 1
                else:
                    res.add((nums[left] ,nums[right] ,nums[i]))
                    left += 1
                    right -= 1
        return [list(t) for t in res]

                
                
