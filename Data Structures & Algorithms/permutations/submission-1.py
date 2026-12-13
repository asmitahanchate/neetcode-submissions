class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # if len(nums) == 0:
        #     return [[]] # Base case last element

        # permutations = self.permute(nums[1:])
        # result = []
        # for p in permutations:
        #     for i in range(len(p) + 1):
        #         pCopy = p.copy()
        #         pCopy.insert(i, nums[0])
        #         result.append(pCopy)
        # return result

        result = []
        def backtrack(path):
            # All orders so num <= path[-1] does not matter
            # result.append(path[:]) empty won't work so don't do this
            # Base case
            if len(path) == len(nums):
                result.append(path[:])
                return
            for num in nums:
                if num in path:
                    continue
                path.append(num)
                backtrack(path)
                path.pop()
        backtrack([])
        return result
