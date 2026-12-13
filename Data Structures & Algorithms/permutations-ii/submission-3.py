class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        # def helper(i,nums):
        #     if i == len(nums):
        #         return [[]]
        #     result = []
        #     permutations = helper(i+1, nums)

        #     for p in permutations:
        #         for j in range(len(p) + 1):
        #             pCopy = p.copy()
        #             pCopy.insert(j, nums[i])
        #             if pCopy not in result:
        #                 result.append(pCopy)
        #     return result
        # return helper(0,nums)

        # # Time complexity - O(n^2 * n!)
        # # Space complexity - o(n * n!)
        # Backtracking

        # result = []
        # def helper(nums,output):
        #     seen = set()
        #     if len(nums) == 0:
        #         result.append(output[:])
        #         return
        #     for i in range(len(nums)):
        #         val = nums.pop(i)
        #         output.append(val)
        #         if val not in seen:
        #             helper(nums,output)
        #         seen.add(val)
        #         output.pop()
        #         nums.insert(i,val)
        #     return result
        # return helper(nums,[])
        # # Time complexity - O(n*n!)


        # Might contain duplicates
        # Remove if num in path : continue. Don't skip it

        result = []
        def backtrack(path):
            # Base case
            if len(path) == len(nums):
                result.append(path[:])
                return
            for num in set(nums):
                if path.count(num) == nums.count(num):
                    continue
                path.append(num)
                backtrack(path)
                path.pop()
        backtrack([])
        return result
