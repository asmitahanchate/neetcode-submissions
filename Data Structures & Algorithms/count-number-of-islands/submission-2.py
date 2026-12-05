class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS ,COLS = len(grid), len(grid[0])
        numsIslands = 0

        # Actual DFS 
        def dfs (r,c):
            # Down, up, right, left
            directions = [[1,0],[-1,0],[0,1],[0,-1]]
            # Base case 
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or grid[r][c] == "0":
                return 
            grid[r][c] = "0" # Sink the island
            for dr, dc in directions:
                dfs(r+dr, c+dc)

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    dfs (r,c)
                    numsIslands += 1
        return numsIslands
        

