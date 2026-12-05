class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        combinations = []
        # Here we don't care about k so no base case

        def dfs(i, nums, result, combinations, target):
            # Base case. index goes out of bounds
            if sum(combinations) == target:
                result.append(combinations.copy())
                return 
            if i >= len(nums) or sum(combinations)> target:
                return # pop back up we don't need this
            # To include 
            combinations.append(nums[i])
            # We can call it on the same number as many times so not i+1
            dfs(i, nums, result, combinations, target)
            # To not include
            combinations.pop()
            dfs(i+1, nums, result, combinations, target)
        dfs(0, nums, result, combinations, target)
        return result
