class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # 각 노드의 선행 노드들을 bitmask로 저장
        predecessors = [0] * n

        for u, v in edges:
            predecessors[v] |= (1 << u)

        # DP 초기화
        size = 1 << n
        dp = [-1] * size
        dp[0] = 0

        # 모든 mask 탐색
        for mask in range(size):

            # 도달할 수 없는 상태는 건너뛰기
            if dp[mask] == -1:
                continue

            # 다음 노드의 위치
            position = mask.bit_count() + 1

            # 다음에 처리할 노드 탐색
            for i in range(n):

                # 이미 처리한 노드라면 건너뛰기
                if mask & (1 << i):
                    continue

                # 선행 노드가 모두 처리되지 않았다면 건너뛰기
                if (predecessors[i] & mask) != predecessors[i]:
                    continue

                # 다음 상태 갱신
                next_mask = mask | (1 << i)

                profit = dp[mask] + score[i] * position

                dp[next_mask] = max(dp[next_mask], profit)

        return dp[size - 1]