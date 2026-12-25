class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        n = len(nums)

        l = 0
        r = n - 1

        min_num = float('inf')
        # l < r leaves l == r at one value at the end
        # l <= r leaves when the value is not there so we it can leave without finding one
        while (l < r):
            m = l + (r - l) // 2
            print(m)

            if (nums[m] > nums[r]):
                l = m + 1
            else:
                r = m
            
        return nums[l]
