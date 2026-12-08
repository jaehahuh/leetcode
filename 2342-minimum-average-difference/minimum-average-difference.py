class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total = sum(nums)
        n = len(nums)
        left_sum = 0
        min_diff = float('inf')
        min_diff_index = 0
        for i in range(n):
            left_sum += nums[i]
            right_sum = total - left_sum

            left_avg = left_sum//(i+1)
            right_avg = right_sum//(n-i-1) if i < n - 1 else 0
            
            abs_diff = abs(left_avg - right_avg)
            if abs_diff < min_diff:
                min_diff = abs_diff
                min_diff_index = i
        
        return min_diff_index