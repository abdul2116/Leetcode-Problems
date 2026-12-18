class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        P = [0] * (n + 1)      # P[i] = nums[0] + ... + nums[i-1]
        C = [0] * (n + 1)      # C[i] = cost[0] + ... + cost[i-1]
        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        INF = float("inf")
        dp = [INF] * (n + 1)   # dp[l] = best cost to split nums[l..n-1]
        dp[n] = 0

        for l in range(n - 1, -1, -1):
            for r in range(l, n):
                seg = P[r + 1] * (C[r + 1] - C[l]) + k * (C[n] - C[l])
                dp[l] = min(dp[l], seg + dp[r + 1])
        return dp[0]