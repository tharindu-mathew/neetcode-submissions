class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        s = 0
        e = len(numbers) - 1

        while (s < e):
            add = numbers[s] + numbers[e]
            if (add == target):
                return [s+1, e+1]
            elif (add < target):
                s += 1
            else:
                e -= 1

        return [-1, -1]