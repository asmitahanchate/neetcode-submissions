from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        sorted_nums = dict(sorted(freq.items(), key=lambda item: item[1], reverse=True))
        result = list(sorted_nums.keys())[:k]
        return result
