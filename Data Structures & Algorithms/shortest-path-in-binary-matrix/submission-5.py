class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        q = deque()
        visited = set()
        # Base case if source or origin is 1 then return -1
        if grid[0][0] == 1 or grid[ROWS-1][COLS-1] == 1:
            return -1 
        q.append((0,0))
        visited.add((0,0))
        length = 1
        # 8 directions
        directions = [[1,0],[0,1],[-1,0],[0,-1],[1,-1],[-1,1],[1,1],[-1,-1]]


        while q:
            for i in range(len(q)):
                r,c = q.popleft()
                if r == ROWS - 1 and c == COLS -1:
                    return length
                for dr,dc in directions:
                    if r+dr < 0 or c+dc < 0 or r+dr == ROWS or c+dc == COLS or grid[r+dr][c+dc] == 1 or (r+dr,c+dc) in visited:
                        continue
                    q.append((r+dr,c+dc))
                    visited.add((r+dr,c+dc))
            length += 1
        return -1 
                