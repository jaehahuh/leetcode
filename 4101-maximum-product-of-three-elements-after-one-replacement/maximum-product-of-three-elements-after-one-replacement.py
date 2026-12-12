class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort(key=abs)
        return abs(nums[-1] * nums[-2]) * (10**5)