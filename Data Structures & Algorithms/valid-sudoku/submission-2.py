class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # rows = defaultdict(set)
        # cols = defaultdict(set)
        # squares = defaultdict(set)

        # for r in range(9):
        #     for c in range(9):
        #         if board[r][c] == ".":
        #             continue
        #         # Base case failure
        #         if board[r][c] in rows[r] or board[r][c] in cols[c] or board[r][c] in squares[(r//3,c//3)]:
        #             return False
        #         rows[r].add(board[r][c])
        #         cols[c].add(board[r][c])
        #         squares[(r//3, c//3)].add(board[r][c])
        # return True

        # Time complexity - O(n^2)
        # Space complexity - O(n ^ 2)


        # Squares will have a key (r//3 and c//3)
        # rows, cols and squares can be basically thought of as lists 
        # defaultdict is used when if a key is not present, it automatically assigns
        # an empty whatever e.g., below an empty set will be assigned
        rows = defaultdict(set)
        cols = defaultdict(set)
        squares = defaultdict(set)

        for r in range(9):
            for c in range(9):
                # if empty, continue
                if board[r][c] == ".":
                    continue
                if (board[r][c] in rows[r] or board[r][c] in cols[c] or
                board[r][c] in squares[(r//3,c//3)]):
                    return False
                #Otherwise
                rows[r].add(board[r][c])
                cols[c].add(board[r][c])
                squares[(r//3,c//3)].add(board[r][c])
        return True
            
