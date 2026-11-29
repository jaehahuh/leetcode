class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return
        if self.rank[root_a] < self.rank[root_b]:
            self.parent[root_a] = root_b
        elif self.rank[root_a] > self.rank[root_b]:
            self.parent[root_b] = root_a
        else:
            self.parent[root_b] = root_a
            self.rank[root_a] += 1

class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        uf = UnionFind(n)
        result = []

        for u, v in requests:
            root_u, root_v = uf.find(u), uf.find(v)
            
            if root_u == root_v:
                result.append(True)
                continue
            
            can_merge = True
            for x, y in restrictions:
                root_x, root_y = uf.find(x), uf.find(y)
                if (root_x == root_u and root_y == root_v) or (root_x == root_v and root_y == root_u):
                    can_merge = False
                    break

            if can_merge:
                uf.union(root_u, root_v)
                result.append(True)
            else:
                result.append(False)

        return result 