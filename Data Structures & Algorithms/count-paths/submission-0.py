class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        grid = [1] * n
        
        for i in range(1, m):
            prev_j = 1
            for j in range(1, n):
                grid[j] = grid[j] + prev_j
                prev_j = grid[j]

        return grid[n - 1]

