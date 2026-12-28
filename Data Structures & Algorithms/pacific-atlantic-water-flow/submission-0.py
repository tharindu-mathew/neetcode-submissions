class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        if len(heights) == 0:
            return [[]]
        
        rows = len(heights)
        cols = len(heights[0])

        ptoa = set()
        atop = set()

        def dfs(r, c, prev, visited):
            if not (0 <= r < rows and 0 <= c < cols):
                return False
            if heights[r][c] < prev or (r, c) in visited:
                return False
            
            visited.add((r, c))
            
            dfs(r+1, c, heights[r][c], visited)
            dfs(r-1, c, heights[r][c], visited)
            dfs(r, c+1, heights[r][c], visited)
            dfs(r, c-1, heights[r][c], visited)
            
            return False

        #pacific to atlantic
        for r in range(rows):
            dfs(r, 0, float('-inf'), ptoa)
            dfs(r, cols - 1, float('-inf'), atop)

        #atop
        for c in range(cols):
            dfs(0, c, float('-inf'), ptoa)
            dfs(rows - 1, c, float('-inf'), atop)

        return [[a, b] for (a, b) in atop & ptoa]