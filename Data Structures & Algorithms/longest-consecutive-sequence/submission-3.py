class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        tracker = set()

        for n in nums:
            tracker.add(n)

        longest = 0

        for n in nums:
            if (n-1) in tracker:
                continue
            else:
                curr = n
                length = 1
                while (curr + 1) in tracker:
                    length += 1
                    curr += 1
                longest = max(length, longest)
        
        return longest
