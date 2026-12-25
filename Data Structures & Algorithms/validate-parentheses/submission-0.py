class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        mp = {"]": "[",
                "}": "{",
                ")": "("
            }

        for c in s:
            if c in "[({":
                stack.append(c)
                continue
            if c in mp:
                if stack and stack[-1] == mp[c]:
                    stack.pop()
                else:
                    #print(c, stack)
                    return False
        
        return len(stack) == 0
            
            