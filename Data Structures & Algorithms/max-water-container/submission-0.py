class Solution:
    def maxArea(self, heights: List[int]) -> int:
        s = 0
        e = len(heights) - 1

        max_area = 0

        while (s < e):
            hs = heights[s]
            he = heights[e]
            area = (e - s) * min(hs, he)
            max_area = max(area, max_area)

            if (hs <= he):
                s += 1
            else:
                e -= 1
        
        return max_area
