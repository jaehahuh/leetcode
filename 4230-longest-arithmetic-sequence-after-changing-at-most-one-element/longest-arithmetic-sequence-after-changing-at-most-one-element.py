
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        diff = [nums[i+1] - nums[i] for i in range(n-1)]
        m = len(diff)

        left = [1] * m
        for i in range(1, m):
            if diff[i] == diff[i-1]:
                left[i] = left[i-1] + 1

        right = [1] * m
        for i in range(m-2, -1, -1):
            if diff[i] == diff[i+1]:
                right[i] = right[i+1] + 1

        max_len = max(left) + 1
        result = min(n, max_len + 1)

        for i in range(1, n-1):
            d = nums[i+1] - nums[i-1]

            if d % 2 != 0:
                continue

            delta = d // 2

            # 왼쪽과 독립적으로 판단
            l = 0
            if i >= 2 and diff[i-2] == delta:
                l = left[i-2]

            # 오른쪽과 독립적으로 판단
            r = 0
            if i+1 < m and diff[i+1] == delta:
                r = right[i+1]

            result = max(result, l + r + 3)

        return result