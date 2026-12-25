class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        tracker =  {}
        for i, v in enumerate(nums):
            if target-v in tracker:
                return [tracker[target-v], i]
            tracker[v] = i
        return [-1, -1]
        