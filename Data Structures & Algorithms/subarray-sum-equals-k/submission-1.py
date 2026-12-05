class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        result = 0
        running_total = 0
        prefixSum = {0:1}

        for num in nums:
            running_total += num
            difference = running_total - k
            result += prefixSum.get(difference, 0)
            prefixSum[running_total] = 1 + prefixSum.get(running_total,0)
        return result

        # Lets take an example of [1,2,3], k =3
        # Prefix sum has {0:1}
        # num = 1, runningTotal = 0+1 = 1, difference = 1-3=(-2), result = 0
        # prefixSum{0:1, 1:1}
        # num = 2, runningTotal = 1+2 = 3, difference = 3-3= 0, result = 0+1 = 1
        # prefixSum{0:1, 1:1, 3:1}
        # num = 3, runningTotal = 3+3 = 6, difference = 6-3 =3, result = 1+1 = 2
        # prefixSum{0:1, 1:1, 3:1, 6:1}

        # Time complexity - O(n)
        # Space complexity = O(1)


        