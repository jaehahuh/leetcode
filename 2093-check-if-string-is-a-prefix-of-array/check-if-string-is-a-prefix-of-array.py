class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        new_s = ''
        for i, word in enumerate(words):
            new_s += word
            if len(new_s) >= len(s):
                return new_s == s
        return False