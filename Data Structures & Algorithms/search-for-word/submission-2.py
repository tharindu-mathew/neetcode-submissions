class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        if len(board) == 0:
            return len(word) == 0

        def backtrack(row, col, i):
            if i == len(word):
                return True

            if (not(0 <= row < len(board) and 0 <= col < len(board[0]))):
                return False
           
            if board[row][col] != word[i]:
                return False
            
            board[row][col] = "#"
            r1 = backtrack(row+1, col, i+1)
            r2 = backtrack(row-1, col, i+1)
            r3 = backtrack(row, col+1, i+1)
            r4 = backtrack(row, col-1, i+1)
            board[row][col] = word[i]

            return (r1 or r2 or r3 or r4)
            
        
        for i in range(len(board)):
            for j in range(len(board[0])):
                if backtrack(i, j, 0):
                    return True

        return False

