class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
         # Use BFS because we have to run this simultaneuosly from the rotten oranges
         # DFS would have taken longer and is inefficient in this case
         # Run a dry-run visualize before choosing a traversal

        # Pre work as always
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        q = deque()
        time,fresh = 0, 0 
        directions = [[1,0],[0,1],[-1,0],[0,-1]]

         # First check how many fresh are there and rotten too for adding to the q
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    #Fresh
                    fresh += 1
                if grid[r][c] == 2:
                    # Rotten
                    q.append((r,c))
        # Main loop bfs

        while q and fresh > 0:
            for i in range(len(q)):
                row, col = q.popleft()
                for dr, dc in directions:
                    nr, nc = row + dr, col + dc
                    if nr < 0 or nr == ROWS or nc < 0 or nc == COLS or grid[nr][nc] != 1 or (nr,nc) in visited:
                        continue
                    visited.add((nr,nc))
                    q.append((nr,nc))
                    fresh -= 1
            time += 1
        return time if fresh == 0 else -1
        
                