class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += str(len(s)) + "#" + s
        return encoded

    def decode(self, s: str) -> List[str]:
        i = 0
        curr_digit = 0
        
        words = []

        print(s)

        while (i < len(s)):
            if (s[i].isdigit()):
                curr_digit = curr_digit * 10 + int(s[i])
                i += 1
            elif s[i] == '#':
                words.append(s[i+1:i+1+curr_digit])
                i = i+1+curr_digit
                curr_digit = 0
            else:
                print(i, curr_digit)
                break
        
        return words
                
