class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen_c = {}
        seen_r = {}
        seen_b = {}
        for r in range(9):
            for c in range(9):
                value = board[r][c]
                if value == '.':
                    continue
                if value in seen_c and seen_c[value] == c:
                    return False
                else:
                    seen_c[value] = c 
                if value in seen_r and seen_r[value] == r:
                    return False
                else:
                    seen_r[value] = r
                if value in seen_b and seen_b[value] == [r//3, c//3]:
                    return False
                else:
                    seen_b[value] = [r//3, c//3]
        return True



            
