class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)

        # Phase 1: difference array, then running sum
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n - 1, i + v) + 1] -= 1

        covered = [False] * n
        run = 0
        for i in range(n):
            run += diff[i]
            covered[i] = run > 0

        # Phase 2: greedy, cover each dark stretch from the left
        ans = 0
        i = 0
        while i < n:
            if covered[i]:
                i += 1
            else:
                ans += 1       # place a bulb at i + 1, covering i, i+1, i+2
                i += 3
        return ans