class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        left = [1] * n
        right = [1] * n

        # 왼쪽에서 오른쪽으로 진행
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                left[i] = left[i - 1] + 1

        # 오른쪽에서 왼쪽으로 진행
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # 변경하지 않는 경우도 고려
        result = max(left)

        # 각 원소를 하나씩 변경한다고 가정
        for i in range(n):
            # i번째 원소를 변경하여 왼쪽 구간과 연결
            l = left[i - 1] if i > 0 else 0
            r = right[i + 1] if i < n - 1 else 0

            # 양쪽 구간을 연결할 수 있는 경우
            if i > 0 and i < n - 1:
                if nums[i - 1] <= nums[i + 1]:
                    result = max(result, l + 1 + r)
                else:
                    result = max(result, l + 1, r + 1)
            else:
                result = max(result, l + 1 + r)

        return min(result, n)