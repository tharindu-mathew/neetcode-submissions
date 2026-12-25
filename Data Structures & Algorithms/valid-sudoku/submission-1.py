class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            tracker_rows = set()
            tracker_cols = set()

            for j in range(9):
                if board[i][j] in tracker_rows:
                    #print(i, j)
                    return False
                
                if board[i][j] != ".":
                    tracker_rows.add(board[i][j])

                if board[j][i] in tracker_cols:
                    #print(i, j)
                    return False

                if board[j][i] != ".":
                    tracker_cols.add(board[j][i])

        for i in range(3):
            for j in range(3):
                tracker = set()
                for k in range(3):
                    for l in range(3):
                        row = i * 3 + k
                        col = j * 3 + l

                        curr = board[row][col]

                        if curr == ".":
                            continue

                        if curr in tracker:
                            #print(curr, i, j, k, l)
                            return False

                        tracker.add(curr)
        
        return True
        