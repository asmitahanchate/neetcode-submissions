class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.matrix = matrix
        # Prefix sums
        ROWS , COLS = len(matrix), len(matrix[0])
        self.newMatrix = [[0] * (COLS+1) for c in range(ROWS+1)]
        # New matrix will have a row above filled with zeroes and a column on the left filled with zeroes
        for r in range(ROWS):
            prefix = 0
            for c in range(COLS):
                prefix += matrix[r][c]
                above = self.newMatrix[r][c+1] # Row above is r+1 - 1 i.e., r
                self.newMatrix[r+1][c+1] = prefix + above

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        row1, row2, col1, col2 = row1 + 1, row2 + 1, col1 + 1 , col2 + 1
        # Offset by 1 in the beginning itself so as to not cause nay issues
        bottomRight = self.newMatrix[row2][col2]
        above = self.newMatrix[row1-1][col2]
        left = self.newMatrix[row2][col1-1]
        topLeft = self.newMatrix[row1-1][col1-1]

        return bottomRight - above - left + topLeft






# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)