class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:

        # Use BFS and instead of visited just change the color 
        q = deque()
        ROWS, COLS = len(image), len(image[0])
        if image[sr][sc] == color:
            return image #Not sure what to return when it says return early
        orig_color = image[sr][sc]
        q.append((sr,sc))
        image[sr][sc] = color #Instead of visited keep this count

        directions = [[0,1],[0,-1],[-1,0],[1,0]]
        while q:
            r,c = q.popleft()
            for dr,dc in directions:
                if r+dr < 0 or c+dc < 0 or r+dr == ROWS or c+dc == COLS or image[r+dr][c+dc] != orig_color:
                    continue
                image[r+dr][c+dc] = color
                q.append((r+dr,c+dc))
        return image
