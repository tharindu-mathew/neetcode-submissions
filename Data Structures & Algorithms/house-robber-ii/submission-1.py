class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
            
        def dp(nums : List[int]):
            n = len(nums)
            if n == 0:
                return 0
            if n == 1:
                return nums[0]

            sum_n_2 = 0
            sum_n_1 = nums[0]
            curr = max(nums[0], nums[1])
            for i in range(2, len(nums)):
                sum_n_2 = sum_n_1
                sum_n_1 = curr
                curr = max(sum_n_1, nums[i] + sum_n_2)
            return curr

        # break it into two problems, including last house and not including last house
        # including last house 1..n-1 (0 index)
        # not including 0..n-2
        return max(dp(nums[1:]), dp(nums[:-1]))
        