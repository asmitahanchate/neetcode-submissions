class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # ROWS, COLS = len(grid), len(grid[0])
        # result = []

        # def dfs(r,c):
        #     directions = [[1,0], [-1,0], [0,1], [0,-1]]
        #     # Base case
        #     if r <0 or c < 0 or r >= ROWS or c >= COLS or grid[r][c] == 0:
        #         return 0
        #     area = 1
        #     grid[r][c] = 0
        #     for dr, dc in directions:
        #         area += dfs(r+dr, c+dc)
        #     return area


        # # Main Loop
        # for r in range(ROWS):
        #     for c in range(COLS):
        #         if grid[r][c] == 1:
        #             result.append(dfs(r,c))
        # return max(result) if result else 0

        # Time complexity - O(m*n)
        # Space complexity - O(m*n)

        # Using DFS
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()

        def dfs(r,c):
            if r < 0 or r == ROWS or c < 0 or c == COLS or grid[r][c] == 0 or (r,c) in visited:
                return 0 
            visited.add((r,c))
            # Return current cell + dfs response
            return 1 + (dfs(r+1,c) + dfs(r-1,c) + dfs(r,c+ 1) + dfs(r,c- 1))
        
        # Main loop
        area = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    area = max(area,dfs(r,c))
        return area

        