class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        base_cost = k * sum(cost)

        # 직선: y = slope * x + intercept
        line_slopes = [0]
        line_intercepts = [0]

        head_index = 0
        nums_prefix_sum = 0
        cost_prefix_sum = 0
        min_total_cost = 0

        for num, weight in zip(nums, cost):

            # Prefix Sum 갱신
            nums_prefix_sum += num
            cost_prefix_sum += weight

            # 현재 x에서 가장 작은 직선값 찾기
            minimum_line_value = (
                line_slopes[head_index] * nums_prefix_sum
                + line_intercepts[head_index]
            )

            # 더 작은 값을 제공하는 직선이 있으면 앞의 직선 제거
            while len(line_slopes) - head_index > 1:

                next_line_value = (
                    line_slopes[head_index + 1] * nums_prefix_sum
                    + line_intercepts[head_index + 1]
                )

                if next_line_value <= minimum_line_value:
                    head_index += 1
                    minimum_line_value = next_line_value
                else:
                    break

            # 현재까지의 최소 비용 계산
            min_total_cost = (
                nums_prefix_sum * cost_prefix_sum
                + base_cost
                + minimum_line_value
            )

            # 새로운 직선 생성
            new_slope = -cost_prefix_sum

            new_intercept = (
                min_total_cost - k * cost_prefix_sum
            )

            # 불필요한 직선 제거
            while len(line_slopes) - head_index > 1:

                last_slope = line_slopes[-1]
                last_intercept = line_intercepts[-1]

                second_last_slope = line_slopes[-2]
                second_last_intercept = line_intercepts[-2]

                # 세 직선의 교차점 관계 확인
                is_middle_line_obsolete = (
                    (last_intercept - second_last_intercept)
                    * (last_slope - new_slope)
                    >=
                    (new_intercept - last_intercept)
                    * (second_last_slope - last_slope)
                )

                if is_middle_line_obsolete:
                    line_slopes.pop()
                    line_intercepts.pop()
                else:
                    break

            # 새로운 직선 추가
            line_slopes.append(new_slope)
            line_intercepts.append(new_intercept)

        return min_total_cost
