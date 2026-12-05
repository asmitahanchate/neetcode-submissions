class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        currSum = 0
        prefixSums ={0:1} #Base case of 0 i.e., nothing that has a prefix sum of 1 
        for n in nums:
            currSum += n
            diff = currSum - k  
            res += prefixSums.get(diff,0)
            prefixSums[currSum] = 1 + prefixSums.get(currSum,0)
        return res