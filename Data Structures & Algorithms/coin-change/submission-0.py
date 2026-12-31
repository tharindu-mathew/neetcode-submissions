class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        dp = {0 : 0}
        def dfs(target):
            if target < 0:
                return -1
            if target == 0:
                return 0

            if target in dp:
                return dp[target]

            res = float('inf')
            for coin in coins:
                curr = dfs(target-coin)
                if curr >= 0:
                    res = min(res, 1 + curr)
            
            if res == float('inf'):
                res = -1
            
            dp[target] = res
            return res

        return dfs(amount)