class Solution:
    def rob(self, nums: List[int]) -> int:
        
        def rec(n):
            if n == 0:
                return 0
            if n == 1:
                return nums[0]
        
        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return nums[0]
        
        sum_i_minus_1 = nums[0]
        sum_i_minus_2 = 0
        curr_sum = max(nums[1], nums[0])
        
        for i in range(2, len(nums)):
            sum_i_minus_2 = sum_i_minus_1
            sum_i_minus_1 = curr_sum
            curr_sum = max(sum_i_minus_2 + nums[i], sum_i_minus_1)

        return curr_sum