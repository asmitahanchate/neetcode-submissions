class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify(nums) 
        # Keep popping the smaller elements until only k elements are left
        for _ in range(len(nums) - k):
            heapq.heappop(nums)
        # E.g., 2nd largest our of 6 so keep popping till last 2 elements are left and then you'll get second largest
        return heapq.heappop(nums)
        