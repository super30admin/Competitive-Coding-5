#Problem 1

# For each cell, we check whether the digit has already appeared in:
# the same row
# the same column
# the same 3×3 box

# We track these using three hash sets:
# rows[r] keeps digits seen in row r
# cols[c] keeps digits seen in column c
# squares[(r // 3, c // 3)] keeps digits in the 3×3 box
# If a digit appears again in any of these places, the board is invalid.

#T: O(n^2)
#S: O(n^2)

class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = collections.defaultdict(set)
        cols = collections.defaultdict(set)
        squares = collections.defaultdict(set)

        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue

                if board[r][c] in rows[r] or board[r][c] in cols[c] or board[r][c] in squares[(r//3, c//3)]:
                    return False

                rows[r].add(board[r][c])
                cols[c].add(board[r][c])
                squares[(r//3, c//3)].add(board[r][c])

        return True