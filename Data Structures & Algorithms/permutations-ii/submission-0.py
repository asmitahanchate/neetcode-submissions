class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        def helper(i,nums):
            if i == len(nums):
                return [[]]
            result = []
            permutations = helper(i+1, nums)

            for p in permutations:
                for j in range(len(p) + 1):
                    pCopy = p.copy()
                    pCopy.insert(j, nums[i])
                    if pCopy not in result:
                        result.append(pCopy)
            return result
        return helper(0,nums)