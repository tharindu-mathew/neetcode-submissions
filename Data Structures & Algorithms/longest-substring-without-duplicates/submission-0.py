class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        tracker = defaultdict(int)
        n = len(s)
        start, end = 0, 0
        maximum = 0

        while (end < n):
            # print(start, end, maximum)
            while (tracker[s[end]] == 1):
                tracker[s[start]] -= 1
                start += 1

            tracker[s[end]] += 1
            end += 1
            length = end - start
            maximum = max(maximum, length)

        return maximum
    
        