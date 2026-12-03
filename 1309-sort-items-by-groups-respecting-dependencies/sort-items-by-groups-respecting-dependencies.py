class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        # 그룹이 없는 아이템에 새로운 그룹 번호 할당
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # 그래프와 진입 차수 초기화
        group_graph = [[] for _ in range(m)]
        item_graph = [[] for _ in range(n)]

        group_indegree = [0] * m
        item_indegree = [0] * n

        # 그래프 생성
        for item in range(n):
            for prev in beforeItems[item]:

                # prev -> item

                if group[prev] == group[item]:
                    # 같은 그룹이면 아이템 그래프에 추가
                    item_graph[prev].append(item)
                    item_indegree[item] += 1

                else:
                    # 다른 그룹이면 그룹 그래프에 추가
                    group_graph[group[prev]].append(group[item])
                    group_indegree[group[item]] += 1

        # 그룹 그래프 위상 정렬
        group_order = self.topological_sort(
            group_graph,
            group_indegree
        )

        if len(group_order) != m:
            return []

        # 각 그룹 내부 아이템 그래프 위상 정렬
        items_by_group = [[] for _ in range(m)]

        for item in range(n):
            items_by_group[group[item]].append(item)

        result = []

        for g in group_order:
            items = items_by_group[g]

            # 해당 그룹에 아이템이 없다면 건너뛰기
            if not items:
                continue

            # 그룹 내부 위상 정렬
            sorted_items = self.topological_sort(
                item_graph,
                item_indegree,
                items
            )

            # 사이클이 존재하면 정렬 불가능
            if len(sorted_items) != len(items):
                return []

            result.extend(sorted_items)

        return result

    # 위상 정렬 함수
    def topological_sort(self, graph, indegree, nodes=None):

        # 정렬할 노드가 별도로 지정되지 않았다면
        # 모든 노드를 대상으로 한다.
        if nodes is None:
            nodes = range(len(graph))

        queue = deque()

        # 진입 차수가 0인 노드를 큐에 추가
        for node in nodes:
            if indegree[node] == 0:
                queue.append(node)

        result = []

        while queue:
            current = queue.popleft()
            result.append(current)

            # 현재 노드에서 연결된 다음 노드 확인
            for next_node in graph[current]:
                indegree[next_node] -= 1

                if indegree[next_node] == 0:
                    queue.append(next_node)

        return result