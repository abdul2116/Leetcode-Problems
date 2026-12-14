class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        return self.count(grid) + self.count(grid[::-1])

    def count(self, grid):
        m, n = len(grid), len(grid[0])
        counter = 0
        prev = [0] * n
        for i in range(m - 1, -1, -1):
            cur = [0] * n
            for j in range(n):
                if grid[i][j] == 0:
                    continue
                if j == 0 or j == n - 1:
                    cur[j] = 1
                else:
                    cur[j] = 1 + min(prev[j-1], prev[j], prev[j+1])
                counter += cur[j] - 1
            prev = cur
        return counter


