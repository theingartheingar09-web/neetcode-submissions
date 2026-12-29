class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            check = []
            for b in board[i]:
                if b != '.':
                    check.append(b)
            if len(set(check)) != len(check):
                return False
        for i in range(9):
            check = []
            for j in range(9):
                if board[j][i] != '.':
                    check.append(board[j][i])
            if len(set(check)) != len(check):
                return False
        for i in range(9):
            check = []
            for j in range(3):
                for k in range(3):
                    if board[j+(3*(i//3))][k+(3*(i%3))] != '.':
                        check.append(board[j+(3*(i//3))][k+(3*(i%3))])
            if len(set(check)) != len(check):
                return False
        return True