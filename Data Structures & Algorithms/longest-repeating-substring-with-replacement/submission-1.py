class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        tracker = {}
        l = 0

        for r in range(len(s)):
            tracker[s[r]] = 1 + tracker.get(s[r], 0)

            while (r-l+1 - max(tracker.values()) > k):
               tracker[s[l]] -= 1
               l += 1

        
            res = max(res, r-l+1)
        

        return res

