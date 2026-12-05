class Solution:
    def jump(self, nums: List[int]) -> int:
        # Greedy approach is O(N) and DP is O(n^2)
        # Kind of like BFS 
        # Level of the BFS is the answer but applied on 1D array

        res = l = r = 0

        while r < len(nums) - 1:
            farthest = 0
            for i in range(l, r + 1):
                farthest = max(farthest, i + nums[i])
            l = r + 1
            r = farthest
            res += 1
        return res

        # Time complexity - O(n)
        # Space complexity - O(1)