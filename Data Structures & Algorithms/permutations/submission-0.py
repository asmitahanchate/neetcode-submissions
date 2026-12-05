class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if len(nums) == 0:
            return [[]] # Base case last element

        permutations = self.permute(nums[1:])
        result = []
        for p in permutations:
            for i in range(len(p) + 1):
                pCopy = p.copy()
                pCopy.insert(i, nums[0])
                result.append(pCopy)
        return result
