class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        words = set(wordDict)

        dp = {}


        def dfs(i):
            if i in dp:
                return dp[i]
            if i == len(s):
                return True
            if i > len(s):
                return False

            
            
            for w in words:
                #print(i, i+len(w), len(s))
                #if i+len(w) <= len(s):
                    #print(s[i:i+len(w)])
                if i+len(w) <= len(s) and s[i:i+len(w)] == w and dfs(i+len(w)):
                        dp[i] = True
                        return True
            
            dp[i] = False
            return False
        
        return dfs(0)
            


            