class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        tracker = set()

        l = 0
        for r in range(len(s)):
            while (s[r] in tracker):
                tracker.remove(s[l])
                l += 1

            tracker.add(s[r])
            res = max(r-l+1, res)

        return res