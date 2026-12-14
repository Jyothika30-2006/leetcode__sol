
class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(g):
            dp = [row[:] for row in g]
            ans = 0

            for i in range(1, m):
                for j in range(n):
                    if dp[i][j] == 1:
                        if 0 < j < n - 1:
                            dp[i][j] = 1 + min(
                                dp[i-1][j-1],
                                dp[i-1][j],
                                dp[i-1][j+1]
                            )

                        ans += dp[i][j] - 1

            return ans

        return count(grid) + count(grid[::-1])
