import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        result = right #Anyways this will be the answer if nothing else

        while left <= right:
            k = (left+right) // 2
            hours = 0
            for i in piles:
                hours += math.ceil(i/k)
            if hours <= h:
                result = min(result,k)
                right = k -1
            else:
                left = k + 1
        return result



