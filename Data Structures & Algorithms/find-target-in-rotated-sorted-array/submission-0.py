class Solution:
    def findMinIndex(self, nums:List[int]) -> int:
        l = 0
        r = len(nums) - 1

        while (l < r):
            m = (l + r) // 2
            if (nums[m] > nums[r]):
                l = m + 1
            else:
                r = m
            
        return l

    def search(self, nums: List[int], target: int) -> int:
        minId = self.findMinIndex(nums)
        #print('minId', minId)
        l = 0
        r = len(nums) - 1
        if (nums[minId] > target):
            return -1

        if nums[minId] <= target <= nums[r]:
            l = minId
        else:
            r = minId - 1

        while (l <= r):
            m = (l + r) // 2
            if target == nums[m]:
                return m
            elif target < nums[m]:
                r = m - 1
            else:
                l = m + 1
        
        return -1
