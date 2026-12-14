class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        validStatus = True
        for row in board:
            rowSet = set()
            #checking each row
            for num in row:
                if num in rowSet:
                    return False
                else:
                    if num != ".":
                        rowSet.add(num)

        for col in range(9):
            colSet = set()
            for row in range(9):
                if board[row][col] in colSet:
                    return False                
                else:
                    if board[row][col] != ".":
                        colSet.add(board[row][col])
        for k in range(0,8,3):
            subBoxSet_1 = set()
            subBoxSet_2 = set()
            subBoxSet_3 = set()
            for i in range(k+0,k+3):
                for j in range(0,3):
                    if board[i][j] in subBoxSet_1:
                        return False
                    else:
                        if board[i][j] != ".":
                            subBoxSet_1.add(board[i][j])
                for j in range(3,6):
                    if board[i][j] in subBoxSet_2:
                        return False
                    else:
                        if board[i][j] != ".":
                            subBoxSet_2.add(board[i][j])
                for j in range(6,9):
                    if board[i][j] in subBoxSet_3:
                        return False
                    else:
                        if board[i][j] != ".":
                            subBoxSet_3.add(board[i][j])

        return validStatus