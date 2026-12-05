class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # Not all test cases pass. This is a bit tricky so medium level question
        # result = []
        # for i in range(len(nums1)):
        #     if nums1[i] in nums2:
        #         idx = nums2.index(nums1[i])
        #         if idx != len(nums2)-1 and nums2[idx+1] > nums2[idx]:
        #             result.append(nums2[idx+1])
        #         else:
        #             result.append(-1)
        # return result

        # Neetcode solution
        freq = {num:idx for idx, num in enumerate(nums1)}
        result = [-1] * len(nums1)
        stack = []
        for i in range(len(nums2)):
            current = nums2[i]
            while stack and current > stack[-1]: #Look at the last element in the stack
                val = stack.pop()
                idx = freq[val]
                result[idx] = current 
            if current in freq:
                stack.append(current)
        return result