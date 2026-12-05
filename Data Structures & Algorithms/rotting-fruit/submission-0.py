class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        q = deque()
        fresh = 0
        time = 0
        directions = [[1,0], [-1,0], [0,1], [0,-1]]


        # Get the coordinates of the rotten fruit and see if there's any fresh ones
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    q.append((r,c))
        # Now base case also considers the fruits being fresh
        while q and fresh > 0:
            qlen = len(q)
            for i in range(qlen):
                r, c = q.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    # Base cases 
                    if nr < 0 or nc < 0 or nr == ROWS or nc == COLS or grid[nr][nc] != 1:
                        continue
                    grid[nr][nc] = 2
                    q.append((nr,nc))
                    fresh -= 1
            time += 1
        return time if fresh == 0 else -1