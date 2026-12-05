class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        numss = sorted(nums)

        for idx in range(len(numss)):
            if idx > 0 and numss[idx] == numss[idx - 1]:
                continue 
            left = idx + 1
            right = len(nums) - 1 
            while left < right:
                if numss[idx] + numss[left] + numss[right] == 0:
                    result.append([numss[idx], numss[left], numss[right]])
                    left += 1
                    right -= 1
                    # Skipping duplicates and moving both pointers
                    while left < right and numss[left] == numss[left - 1]:
                        left += 1
                    while left < right and numss[right] == numss[right + 1]:
                        right -= 1
                elif numss[idx] + numss[left] + numss[right] < 0:
                    left += 1
                elif numss[idx] + numss[left] + numss[right] > 0:
                    right -= 1
        return result

        #Time complexity - O(n^2)
        # Space complexity - O(n)
                
                
