class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        if n == 0: return []

        premult = [0] * n
        postmult = [0] * n

        premult[0] = nums[0]
        postmult[n-1] = nums[n-1]

        for i in range(1, n):
            premult[i] = premult[i-1] * nums[i]

        for i in range(len(nums)-2, -1, -1):
            postmult[i] = postmult[i+1] * nums[i]

        result = [0] * n
        for i in range(n):
            pre = 1 if i == 0 else premult[i-1]
            post = 1 if i == n-1 else postmult[i+1]
            result[i] = pre * post

        return result