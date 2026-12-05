class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS, COLS = len(matrix), len(matrix[0])
        top, bottom = 0, ROWS -1 # Essentially the last array

        while top <= bottom:
            # The row we have to look at 
            row = (top+bottom) // 2
            # Now within that row
            if target > matrix[row][-1]: # Look at the last value coz thats largest in a sorted row
                top = row + 1 # Go look for target in larger value rows
            elif target < matrix[row][0]:
                bottom = row - 1 # Go look at lower value rows for target
            else:
                break
        
        if not (top<=bottom):
            return False 
        # Now select the row we have to run the binary search algo on after getting top and bottom
        row = (top+bottom) // 2
        left = 0
        right = COLS-1
        while left <= right:
            mid = (left+right) // 2
            if target > matrix[row][mid]:
                left = mid + 1
            elif target < matrix[row][mid]:
                right = mid - 1
            else:
                return True
        return False