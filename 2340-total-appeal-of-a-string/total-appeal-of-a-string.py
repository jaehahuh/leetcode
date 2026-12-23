class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26

        result = 0
        current = 0

        for i, c in enumerate(s):
            idx = ord(c) - ord('a')

            current += i - last[idx]
            result += current

            last[idx] = i

        return result