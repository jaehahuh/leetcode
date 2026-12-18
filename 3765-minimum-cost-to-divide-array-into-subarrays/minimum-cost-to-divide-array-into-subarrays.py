class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        INF = float('inf')

        # Prefix Sum 계산
        nums_prefix_sum = [0] * (n + 1)
        cost_prefix_sum = [0] * (n + 1)

        for index in range(n):
            nums_prefix_sum[index + 1] = (
                nums_prefix_sum[index] + nums[index]
            )

            cost_prefix_sum[index + 1] = (
                cost_prefix_sum[index] + cost[index]
            )

        # previous_dp[i]:
        # 이전 단계에서 i개의 원소를 사용한 최소 비용
        previous_dp = [INF] * (n + 1)
        previous_dp[0] = 0

        answer = INF

        # Subarray 개수를 1개부터 n개까지 늘려가며 계산
        for group_count in range(1, n + 1):

            current_dp = [INF] * (n + 1)

            # 직선: (slope, intercept)
            convex_hull = deque()

            # 가운데 직선이 불필요한지 검사
            def is_middle_line_obsolete(first_line, middle_line,last_line):
                first_slope, first_intercept = first_line
                middle_slope, middle_intercept = middle_line
                last_slope, last_intercept = last_line

                return (
                    (middle_intercept - first_intercept)
                    * (middle_slope - last_slope)
                    >=
                    (last_intercept - middle_intercept)
                    * (first_slope - middle_slope)
                )

            # 현재 subarray 개수에서 DP 계산
            for end_index in range(group_count, n + 1):

                # 마지막 subarray의 시작 위치
                start_index = end_index - 1

                # 이전 DP 결과를 새로운 직선으로 추가
                if previous_dp[start_index] != INF:

                    new_candidate_line = (
                        -cost_prefix_sum[start_index],
                        previous_dp[start_index]
                    )

                    # 불필요한 직선 제거
                    while (
                        len(convex_hull) >= 2
                        and is_middle_line_obsolete(
                            convex_hull[-2],
                            convex_hull[-1],
                            new_candidate_line
                        )
                    ):
                        convex_hull.pop()

                    convex_hull.append(new_candidate_line)

                # 현재 query x 계산
                query_x = (
                    nums_prefix_sum[end_index]
                    + k * group_count
                )

                # query_x에서 최솟값을 주는 직선 찾기
                while len(convex_hull) >= 2:

                    first_slope, first_intercept = convex_hull[0]
                    second_slope, second_intercept = convex_hull[1]

                    first_value = (
                        first_slope * query_x + first_intercept
                    )

                    second_value = (
                        second_slope * query_x + second_intercept
                    )

                    if first_value >= second_value:
                        convex_hull.popleft()
                    else:
                        break

                # 최적 직선을 이용해 DP 계산
                best_slope, best_intercept = convex_hull[0]

                current_dp[end_index] = (
                    query_x * cost_prefix_sum[end_index]
                    + best_slope * query_x
                    + best_intercept
                )

            # 다음 subarray 개수 계산을 위해 갱신
            previous_dp = current_dp

            # 전체 배열을 group_count개의 subarray로 분할한 결과
            answer = min(answer, current_dp[n])

        return answer
