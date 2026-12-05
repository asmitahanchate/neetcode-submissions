class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        # Itration using left and right pointers 
        left, right = 0,1
        result , previous = 1, ""

        while right < len(arr):
            if arr[right-1] > arr[right] and previous != ">":
                result = max(result, right-left +1) # Window size 
                right += 1
                previous = ">" # Set previous to the above sign now
            elif arr[right-1] < arr[right] and previous != "<":
                result = max(result, right-left +1) # Window size 
                right += 1
                previous = "<"
            else:
                # If the signs are equal then 
                right = right + 1 if arr[right] == arr[right-1] else right
                # If equal then skip or else still consider that number for the next thing
                left = right - 1 #Bring left right before right for comparisons
                previous = "" #Set this to whatever, doesn't matter. The only thing we care about is ><
        return result

       