class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        curr = []

        indices = [i for i, n in enumerate(nums)]

        def backtrack():
            if len(curr) == len(nums):
                res.append([nums[m] for m in curr])
                return

            for i in range(0, len(nums)):
                if i not in curr:
                    #print(curr)
                    curr.append(i)
                    backtrack()
                    curr.pop()
        
        backtrack()
        return res
