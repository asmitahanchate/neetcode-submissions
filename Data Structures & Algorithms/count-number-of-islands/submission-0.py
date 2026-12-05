class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        # combination of row being 1 or -1 and column being 1 or -1
        directions = [[1,0], [-1,0], [0,1], [0,-1]]
        visited = set()
        numIslands = 0

        def dfs(r,c):
            # Base case of failure
            if (r<0 or c<0 or r>=ROWS or c>= COLS or grid[r][c] == "0"):
                return 
            
            grid[r][c] = "0"
            for dr, dc in directions:
                dfs(r+dr, c+dc) # Add row and column in that direction i.e., go up down left right
                # For that specific [r][c] if you see a 1
                # This keeps recusively happening until we change all neighboring ones to zeroes

        # Here is where the code starts   
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    dfs(r,c)
                    numIslands += 1
        return numIslands

        # Time xomplexity - O(m*n)
        # Space complexity - O(m*n)