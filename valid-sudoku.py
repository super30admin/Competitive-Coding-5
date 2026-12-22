# Time Complexity : O(1)
# Space Complexity : O(1)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Create 9 sets each for rows, cols and boxes.
#          2. At each cell, check if the current number is in any of the 3 sets. (r//3) * 3 + (c//3) converts a 3 x 3 sub-boxes to a 0 to 8 indexed boxes.
#          3. Return False if the num exists in a set. Else, return True at the end.

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for r in range(9):
            for c in range(9):
                val = board[r][c]

                if val == ".":
                    continue
                
                box_id = (r//3) * 3 + (c//3)

                if val in rows[r] or val in cols[c] or val in boxes[box_id]:
                    return False
                
                rows[r].add(val)
                cols[c].add(val)
                boxes[box_id].add(val)
        return True