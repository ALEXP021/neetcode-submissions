class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [0] * 9
        cols = [0] * 9
        squares = [0] * 9

        for r, row in enumerate(board):
            for c, val in enumerate(row):
                if val == ".":
                    continue

                bit = 1 << (ord(val) - ord('1'))
                sq = (r // 3) * 3 + (c // 3)

                if (rows[r] & bit) or (cols[c] & bit) or (squares[sq] & bit):
                    return False

                rows[r] |= bit
                cols[c] |= bit
                squares[sq] |= bit

        return True
        