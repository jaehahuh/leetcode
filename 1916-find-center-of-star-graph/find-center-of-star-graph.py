class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        graph = defaultdict(list)
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        for key, item in graph.items():
            if len(item) == len(edges):
                return key