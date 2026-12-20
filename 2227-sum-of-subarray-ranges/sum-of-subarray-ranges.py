class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        def sum_max():
            stack = []
            total = 0
            arr = nums + [float('inf')]

            for i, num in enumerate(arr):
                while stack and arr[stack[-1]] < num:
                    idx = stack.pop()
                    left = stack[-1] if stack else -1
                    right = i

                    total += nums[idx] * (idx - left) * (right - idx)

                stack.append(i)

            return total
        def sum_min():
            stack = []
            total = 0
            arr = nums + [float('-inf')]

            for i, num in enumerate(arr):
                while stack and arr[stack[-1]] > num:
                    idx = stack.pop()
                    left = stack[-1] if stack else -1
                    right = i

                    total += nums[idx] * (idx - left) * (right - idx)

                stack.append(i)

            return total
            
        return sum_max() - sum_min()