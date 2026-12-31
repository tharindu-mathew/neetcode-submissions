class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        n = len(s)
        dp = [[0] * n for _ in range(n)]

        # init
        for i in range(n):
            dp[i][i] = 1

        max_len = 1
        max_i = 0

        # go along the diagonal j-i = d
        for d in range(1, n):
            for i in range (n-d):
                j = i + d

                if (s[i] == s[j] and (d == 1 or dp[i+1][j-1])):
                    dp[i][j] = 1
                    #print(j-i+1)
                    if j-i+1 > max_len:
                        max_len = j-i+1
                        max_i = i
        
        return s[max_i:max_i+max_len]

        
        