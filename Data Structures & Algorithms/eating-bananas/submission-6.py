class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        right = max(piles)
        left = 1
        result = right

        while left <= right:
            mid = (left+right) // 2
            total = 0
            for i in range(len(piles)):
                total += math.ceil(float(piles[i])/mid)
            if total <= h:
                result = mid
                right = mid -1
            else:
                left = mid + 1
        return result
        

