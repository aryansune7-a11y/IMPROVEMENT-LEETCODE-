class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        def count(grid):
            ans = 0

            dp = [[0] * n for _ in range(m)]

            for r in range(m - 1, -1, -1):
                for c in range(n):

                    if grid[r][c] == 0:
                        continue

                    if r == m - 1 or c == 0 or c == n - 1:
                        dp[r][c] = 1
                    else:
                        dp[r][c] = 1 + min(
                            dp[r + 1][c - 1],
                            dp[r + 1][c],
                            dp[r + 1][c + 1]
                        )

                    ans += dp[r][c] - 1

            return ans

        normal = count(grid)

        inverse = count(grid[::-1])

        return normal + inverse
