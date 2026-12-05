class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        result = 0
        currSum = sum(arr[:k-1])
        for left in range(len(arr) - k+1):
            #We did this because we don't want to go till the end 
            currSum += arr[left + k - 1] #entire window size 
            if (currSum/k) >= threshold:
                result += 1 
            currSum -= arr[left]
        return result
