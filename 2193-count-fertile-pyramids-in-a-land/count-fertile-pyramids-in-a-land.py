class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        result = 0

        # Count pyramids
        dp = [row[:] for row in grid]

        for i in range(m - 2, -1, -1):
            for j in range(n):
                if dp[i][j] == 1:
                    left = dp[i + 1][j - 1] if j > 0 else 0
                    mid = dp[i + 1][j]
                    right = dp[i + 1][j + 1] if j < n - 1 else 0

                    dp[i][j] = 1 + min(left, mid, right)
                    result += dp[i][j] - 1

        # Count inverse pyramids
        dp = [row[:] for row in grid]

        for i in range(1, m):
            for j in range(n):
                if dp[i][j] == 1:
                    left = dp[i - 1][j - 1] if j > 0 else 0
                    mid = dp[i - 1][j]
                    right = dp[i - 1][j + 1] if j < n - 1 else 0

                    dp[i][j] = 1 + min(left, mid, right)
                    result += dp[i][j] - 1

        return result