class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = defaultdict(int)
        for i, num in enumerate(nums):
            pos[num] = i
        for prev, next in operations:
            index = pos[prev]
            nums[index] = next
            pos[next] = index
            del pos[prev]
        
        return nums