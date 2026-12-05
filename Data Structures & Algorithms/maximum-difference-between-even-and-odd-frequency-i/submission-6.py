class Solution:
    def maxDifference(self, s: str) -> int:
        freq = Counter(s)
        print(freq)
        
        max_odd = max([num for num in freq.values() if num % 2 != 0])
        min_even = min([num for num in freq.values() if num % 2 == 0])

        return max_odd - min_even