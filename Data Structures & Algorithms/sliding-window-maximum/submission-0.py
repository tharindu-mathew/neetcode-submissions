class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
    
    # there's a trick here to use queue and keep the max of the sliding window at the end with the INDEX.

        dq = deque()
        res = []

        for r in range(len(nums)):
            while (dq and nums[dq[-1]] < nums[r]):
                dq.pop()

            dq.append(r)

            if r-k >= dq[0]:
                dq.popleft()

            if r >= k-1:
                res.append(nums[dq[0]])

        return res
