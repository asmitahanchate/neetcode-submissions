import math
class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        freq = Counter(nums)
        result = []
        for key,val in freq.items():
            if val > math.floor(len(nums)/3):
                result.append(key)
        return result

        # Time complexity - O(n)
        # Space complexity - O(n)