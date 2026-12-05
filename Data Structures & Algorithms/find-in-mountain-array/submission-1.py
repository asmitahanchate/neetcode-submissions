class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:

        def binary_search(mountainArr, left, right, target,ascending):
            while left <= right:
                mid = (left+right) // 2
                val = mountainArr.get(mid)                                 
                if val  == target:
                    return mid
                elif (val > target) == ascending:
                    right = mid - 1
                else:
                    left = mid + 1 
            return -1        
        

        # Give the min or both function calls 
        # Peak element divides the array
        left, right = 0, mountainArr.length() - 1
        n = mountainArr.length()
        peak = 0
        while left < right:
            mid = (left+right) // 2
            if mountainArr.get(mid) > mountainArr.get(mid+1):
                right = mid
            else:
                left = mid + 1
        peak = left

        found = binary_search(mountainArr,0,peak,target,True)
        if found != -1:                                                 
            return found
        return binary_search(mountainArr,peak+1,n-1,target,False)

        