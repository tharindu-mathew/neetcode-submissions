class Solution:
    def trap(self, height: List[int]) -> int:
        # this trick here is to identify that at each height column the water is min (tallest_left, tallest_right) - height

        left = height[:]
        right = height[:]

        for i in range(1, len(height)):
            left[i] = max(left[i-1], height[i])

        for i in range(len(height) - 2, -1, -1):
            right[i] = max(right[i+1], height[i])

        return sum(min(left[i], right[i]) - height[i] for i in range(len(height)))