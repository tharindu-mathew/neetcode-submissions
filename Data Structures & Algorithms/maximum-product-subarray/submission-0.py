class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        
        best, n, curr_max, curr_min = nums[0], nums[0], nums[0], nums[0]
        for i in range(1, len(nums)):
            n = nums[i]
            candidates = (n, n * curr_max, n * curr_min)
            curr_max, curr_min = max(candidates), min(candidates)
            best = max(best, curr_max)

        return best