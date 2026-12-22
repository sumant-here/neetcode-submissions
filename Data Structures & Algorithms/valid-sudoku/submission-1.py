class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ro = [set() for _ in range(9)]
        co = [set() for _ in range(9)]
        box = [set() for _ in range(9)]
        for r in range (9):
            for c in range (9):
                num = board[r][c]
                if num ==".":
                    continue
                bo = (r//3)*3 +(c//3)
                if num in ro[r] or num in co[c] or num in box[bo]:
                    return False 
                ro[r].add(num)
                co[c].add(num)
                box[bo].add(num) 
        return True 