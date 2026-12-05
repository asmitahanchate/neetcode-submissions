class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        sorted_freq = dict(sorted(freq.items(), key = lambda item: item[1], reverse = True))
        result = list(sorted_freq.keys())[:k]
        return result

        # Time complexity - O(nlogn) for the sorting
        # Space complexity - O(n) for the result

        