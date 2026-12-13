class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        n = len(nums)
        count = 0
        for i in range(0,n,2):
            count += 1
        return count