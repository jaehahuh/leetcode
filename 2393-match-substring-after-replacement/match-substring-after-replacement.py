class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n = len(s)
        m = len(sub)
        map = defaultdict(set)
        for old, new in mappings:
            map[old].add(new)
        
        for i in range(n - m + 1):
            for j in range(m):
                if s[i + j] != sub[j] and s[i + j] not in map[sub[j]]:
                    break
                if j == m - 1:
                    return True
        
        return False