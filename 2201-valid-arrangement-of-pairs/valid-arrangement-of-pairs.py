class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph: dict[int, list[int]] = defaultdict(list)
        out_deg: dict[int, int] = defaultdict(int)
        in_deg: dict[int, int] = defaultdict(int)

        # 방향 그래프 및 각 정점의 진입/진출 차수 구성
        for start, end in pairs:
            graph[start].append(end)
            out_deg[start] += 1
            in_deg[end] += 1

        start_node = pairs[0][0]
        for node in out_deg:
            if out_deg[node] - in_deg[node] == 1:
                start_node = node
                break

        # 스택을 이용한 Hierholzer 알고리즘 (후위 정점 기록)
        stack: list[int] = [start_node]
        rev_path: list[int] = []

        while stack:
            curr = stack[-1]
            if graph[curr]:
                # pop()으로 O(1)에 간선 제거 (순서는 상관없으므로 popleft 대신 pop 사용)
                nxt = graph[curr].pop()
                stack.append(nxt)
            else:
                # 더 이상 나가는 간선이 없으면 경로에 추가하고 백트래킹
                rev_path.append(stack.pop())

        # 역순 정점 경로를 뒤집어 [u, v] 쌍 배열로 변환
        rev_path.reverse()
        return [[rev_path[i], rev_path[i + 1]] for i in range(len(rev_path) - 1)]