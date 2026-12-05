class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        # nums = sorted(nums)
        # left = 0
        # right = len(nums) - 1
        # result = []

        # Maybe keep left and right stationary and have another inner 
        # left and right?
        # while left < right:
        #     a = nums[left]
        #     d = nums[right]
        #     innerleft = left + 1
        #     innerright = right - 1
        #     while innerleft < innerright:
        #         if a + nums[innerleft] + nums[innerright] + d == target:
        #             result.append([a, nums[innerleft], nums[innerright], d])
        #             innerleft += 1
        #             innerright -=1
        #         elif a + nums[innerleft] + nums[innerright] + d > target:
        #             innerright -= 1
        #         else:
        #             innerleft += 1
        #     left += 1
        #     right -=1
        # return result

        # 5/ 24 test cases pass for above 

        # Brute force solution because all the solutions are n ^ 3 
        # The below is n ^ 4. instead just have 2 for loops and have
        # a while loop inside that is two sum two
        # n = len(nums)
        # nums.sort()
        # res = set()

        # for a in range(n):
        #     for b in range(a + 1, n):
        #         for c in range(b + 1, n):
        #             for d in range(c + 1, n):
        #                 if nums[a] + nums[b] + nums[c] + nums[d] == target:
        #                     res.add((nums[a], nums[b], nums[c], nums[d]))
        # return list(res)

        # Recursion for any amount of sum
        result = []
        nums = sorted(nums)
        quad = []
        def kSum(k,start,target):
            if k != 2:
                for i in range(start, len(nums) - k + 1):
                    if i > start and nums[i] == nums[i-1]:
                        continue
                    quad.append(nums[i])
                    kSum(k-1, i+1, target-nums[i])
                    quad.pop()
                return
            # Base case - 2 sum 2 
            l, r = start, len(nums) - 1
            while l < r:
                if nums[l] + nums[r] < target:
                    l += 1
                elif nums[l] + nums[r] > target:
                    r -= 1
                else:
                    result.append(quad + [nums[l] , nums[r]])
                    l += 1
                    while l < r and nums[l] == nums[l -1]:
                        l += 1
        kSum(4, 0, target)
        return result
            

