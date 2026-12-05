class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        left = max(weights)
        right = sum(weights)
        result = right

        def canship(capacity):
            ships = 1
            currCapacity = capacity

            for w in weights:
                if currCapacity - w < 0:
                    # We need a new ship
                    ships += 1
                    # If ships are more than the days then we exit
                    if ships > days:
                        return False
                    # Reset capacity if a new ship is used
                    currCapacity = capacity
                # Keep loading the ship
                currCapacity -= w
            return True
        while left <= right:
            mid = (left+right) // 2
            if canship(mid):
                # Try to find a smaller mid
                result = min(result, mid)
                right = mid - 1
            else:
                left = mid + 1
        return result
        