class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freqs = sorted(Counter(s).values(), reverse=True)
        return sum(freqs[k:])