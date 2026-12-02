class UnionFind:
    def __init__(self, n):
        self.parent = [-1] * n
        self.count = n

    def find(self, x):
        if self.parent[x] < 0:
            return x
        self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, a, b):
        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return False
        
        if self.parent[root_a] > self.parent[root_b]:
            root_a, root_b = root_b, root_a
        
        self.parent[root_a] += self.parent[root_b]
        self.parent[root_b] = root_a
        self.count -= 1
        return True


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        uf = UnionFind(n)
        for a, b in pairs:
            uf.union(a,b)
        
        groups = defaultdict(list)
        for i in range(n):
            groups[uf.find(i)].append(i)
        
        result = list(s)
        for indices in groups.values():
            ch = sorted((s[i] for i in indices), reverse=True)
            for idx in indices:
                result[idx] = ch.pop()
        
        return ''.join(result)