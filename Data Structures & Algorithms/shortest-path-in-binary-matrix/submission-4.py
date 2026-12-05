class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        if grid[0][0] == 1 or grid[ROWS - 1][COLS - 1] == 1:
            return -1
        q = deque()
        visited = set()
        q.append((0,0)) # Becasue we have been told it starts from 0,0
        visited.add((0,0))
        length = 1 # Length to the shortest path
        directions = [[0,1],[0,-1],[1,0],[-1,0],[1,1],[-1,-1],[1,-1],[-1,1]]

        while q:
            for i in range(len(q)):
                r,c = q.popleft()
                if r == ROWS - 1 and c == COLS - 1:
                    return length # Happy path last cell
                # If not then 
                for dr,dc in directions:
                    if r+dr < 0 or c+dc < 0 or r+dr == ROWS or c+dc == COLS or (r+dr,c+dc) in visited or grid[r+dr][c+dc] == 1:
                        continue
                    q.append((r+dr,c+dc))
                    visited.add((r+dr,c+dc))
            length += 1
        return -1
                
        # Time complexity - O(n^2)