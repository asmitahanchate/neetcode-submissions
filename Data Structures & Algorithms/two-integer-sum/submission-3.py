class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        freq = defaultdict(int)
        for idx,num in enumerate(nums):
            if (target - num) in freq:
                return [freq[target-num],idx]
            freq[num] = idx
        # Time complexity - O(n)
        # Space complexity - O(n)
        # Dictionary lookup is still considered O(1) in python