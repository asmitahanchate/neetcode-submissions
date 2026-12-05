class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        # No duplicates or anything so set won't be useful
        count = 0
        currSum = sum(arr[:k-1])
        print(currSum)

        for left in range(len(arr) - k+1):
            currSum += arr[left + k-1] # This is the right pointer (left+k-1)
            if currSum/ k >= threshold:
                count += 1
            currSum -= arr[left]
        return count




        