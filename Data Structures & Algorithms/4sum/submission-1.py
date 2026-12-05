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
        n = len(nums)
        nums.sort()
        res = set()

        for a in range(n):
            for b in range(a + 1, n):
                for c in range(b + 1, n):
                    for d in range(c + 1, n):
                        if nums[a] + nums[b] + nums[c] + nums[d] == target:
                            res.add((nums[a], nums[b], nums[c], nums[d]))
        return list(res)
