class Solution:
    def minWindow(self, s: str, t: str) -> str:
        n = len(t)
        if len(s) < n:
            return ""

        freq = defaultdict(int)
        total = 0
        for c in t:
            freq[c] += 1
            total += 1
        
        l = 0

        wsize = float('inf')
        res = ""
        cnt = 0

        for r in range(len(s)):
            if s[r] in freq:
                freq[s[r]] -= 1
                if (freq[s[r]] >= 0):
                    cnt += 1
                    while cnt == total:
                        curr = r - l + 1
                        if wsize > curr:
                            wsize = curr
                            res = s[l:r+1]
                        if s[l] in freq:
                            freq[s[l]] += 1
                            if (freq[s[l]] > 0):
                                cnt -= 1
                        l += 1
        
        return res


