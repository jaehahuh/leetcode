class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v == 0:
                continue
            
            left = max(0, i-v)
            right = min(n-1, i+v)

            diff[left] += 1
            diff[right + 1] -= 1

        result = 0
        active = 0
        added_right = -1

        for i in range(n):
            active += diff[i]
            
            if active > 0 or i <= added_right:
                continue

            pos = min(i+1,n-1)
            result += 1

            added_right = min(n - 1, pos + 1)
        
        return result