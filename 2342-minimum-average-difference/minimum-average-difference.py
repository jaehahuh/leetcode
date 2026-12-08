class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total = sum(nums)
        n = len(nums)
        left_sum = 0
        min_diff = float('inf')
        min_diff_index = 0
        for i in range(n):
            left_sum += nums[i] 

            if total - left_sum != 0:
                abs_diff = abs(left_sum//(i+1) - (total-left_sum)//(n-i-1))
            else:
                abs_diff = abs(left_sum//(i+1) - 0)
  
            if abs_diff < min_diff:
                min_diff = abs_diff
                min_diff_index = i
        
        return min_diff_index