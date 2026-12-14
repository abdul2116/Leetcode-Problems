class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        return self.count(grid) + self.count(grid[::-1])

    def count(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        counter = 0
        dp = [[0]* n for i in range(m)]
        for i in range(m-1,-1,-1):
            for j in range(n):
                if grid[i][j]==0:
                    continue
                else:
                    if i == m-1 or j == 0 or j == n-1:
                        dp[i][j] = 1
                    else:
                        dp[i][j] = 1 + min(dp[i+1][j-1],dp[i+1][j],dp[i+1][j+1])
                    counter += dp[i][j]-1
        return counter


