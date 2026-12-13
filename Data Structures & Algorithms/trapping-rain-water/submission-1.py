class Solution:
    def trap(self, height: List[int]) -> int:
        maxL, maxR = [], []
        maxLval, maxRval = 0,0
        area = 0
        # The idea is to go through and maintain the largest on the left
        # And the largest on the right
        # Then in the third pass just subtract the building height and add 

        for i in range(len(height)):
            maxLval = max(height[i], maxLval)
            maxL.append(maxLval)
        for i in range(len(height) -1, -1, -1):
            maxRval = max(height[i], maxRval)
            maxR.append(maxRval)
        maxR = maxR[::-1]
        for i in range(len(height)):
            area += min(maxL[i],maxR[i]) - height[i]
        return area