class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freq = Counter(nums)
        print(freq)
        for key, val in freq.items():
            if val >= len(nums) // 2:
                return key
        
        