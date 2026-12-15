class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # ROWS ,COLS = len(grid), len(grid[0])
        # numsIslands = 0
        # directions = [[0,1],[1,0],[-1,0],[0,-1]]

        # # DFS 
        # def dfs (r,c, grid):
        #     if r < 0 or c < 0 or r == ROWS or c == COLS or grid[r][c] == "0":
        #         return 
        #     grid[r][c] = "0" # Mark something else or sink the island
        #     for dr, dc in directions:
        #         dfs(r+dr,c+dc,grid)

        # count = 0
        # for r in range(ROWS):
        #     for c in range(COLS):
        #         if grid[r][c] == "1":
        #             dfs(r,c,grid)
        #             count += 1
        # return count

        # # Using BFS
        # rows, cols = len(grid), len(grid[0])
        # visited = set()
        # numIslands = 0
        # directions = [[0,1],[1,0],[0,-1],[-1,0]]

        # def bfs(r,c):
        #     q = deque()
        #     visited.add((r,c))
        #     q.append((r,c))
        #     while q:
        #         for i in range(len(q)):
        #             r,c = q.popleft()
        #             for dr, dc in directions:
        #                 nr = r + dr 
        #                 nc = c + dc
        #                 if nr < 0 or nc < 0 or nr == rows or nc == cols or grid[nr][nc] == "0" or (nr,nc) in visited:
        #                     continue
        #                 q.append((nr,nc))
        #                 visited.add((nr,nc))

        # for r in range(rows):
        #     for c in range(cols):
        #         if grid[r][c] == "1" and (r,c) not in visited:
        #             bfs(r,c)
        #             numIslands += 1
        # return numIslands
        
        # numIslands = 0
        # ROWS, COLS = len(grid), len(grid[0])
        # # dfs basics 
        # directions = [[1,0], [0,1], [0,-1], [-1,0]]

        # def dfs(r,c):
        #     if r < 0 or c < 0 or r == ROWS or c == COLS or grid[r][c] == '0':
        #         return
        #     #sink the island
        #     grid[r][c] = "0"
        #     for dr, dc in directions:
        #         dfs(r + dr,c + dc)
        # # Main loop
        # for r in range(ROWS):
        #     for c in range(COLS):
        #         if grid[r][c] == "1":
        #             dfs(r,c)
        #             numIslands += 1
        # return numIslands

        # BFS
        numIslands = 0
        q = deque()
        visited = set()
        ROWS, COLS = len(grid), len(grid[0])
        directions = [[0,1], [1,0], [0,-1], [-1,0]]
        
        def bfs(r,c):
            q.append((r,c))
            visited.add((r,c))

            while q:
                for _ in range(len(q)):
                    # Takes a snapshot at a time
                    row, col = q.popleft()
                    for dr, dc in directions:
                        nr, nc = row + dr, col+ dc
                        if nr < 0 or nc < 0 or nr == ROWS or nc == COLS or grid[nr][nc] == "0" or (nr,nc) in visited:
                            continue
                        q.append((nr,nc))
                        visited.add((nr,nc))
                        

        # Main loop
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r,c) not in visited:
                    bfs(r,c)
                    numIslands += 1
        return numIslands
        
            

        
        

