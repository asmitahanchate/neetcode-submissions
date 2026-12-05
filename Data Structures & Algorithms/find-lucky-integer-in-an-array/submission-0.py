class Solution:
    def findLucky(self, arr: List[int]) -> int:
        freq = Counter(arr)
        print(freq)
        maxLucky = 0

        for key,val in freq.items():
            if key == val:
                maxLucky = max(maxLucky, val)
        return maxLucky if maxLucky > 0 else -1