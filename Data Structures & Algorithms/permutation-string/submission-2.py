class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n = len(s1)
        if len(s2) < n:
            return False

        have = [0] * 26
        need = [0] * 26

        for i in range(n):
            need[ord(s1[i]) - ord('a')] += 1
            have[ord(s2[i]) - ord('a')] += 1
            

        for r in range(n, len(s2)):
            if have == need:
                return True
            have[ord(s2[r]) - ord('a')] += 1
            have[ord(s2[r-n]) - ord('a')] -= 1

        return need == have

