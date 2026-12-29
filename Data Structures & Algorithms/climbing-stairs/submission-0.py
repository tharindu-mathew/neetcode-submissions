class Solution:
    def climbStairs(self, n: int) -> int:
        
        mem = {}
        def rec(n):
            if n == 1:
                return 1
            if n == 2:
                return 2

            if n not in mem:
                mem[n] = rec(n-1) + rec(n-2)

            return mem[n]
        
        return rec(n)