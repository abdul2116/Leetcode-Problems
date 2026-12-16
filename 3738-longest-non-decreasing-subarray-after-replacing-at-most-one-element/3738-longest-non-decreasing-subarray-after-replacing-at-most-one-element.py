class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        pref = [1]*n
        suff = [1]*n
        for i in range(1,n):
            if nums[i] >= nums[i-1]:
                pref[i] = pref[i-1]+1
        for j in range(n-2,-1,-1):
            if nums[j] <= nums[j+1]:
                suff[j] = suff[j+1] + 1
        ans = max(pref)

        for i in range(n):
            left = pref[i-1] if i > 0 else 0
            right = suff[i+1] if i < n-1 else 0
            
            if 0 < i < n-1 and nums[i-1] > nums[i+1]:
                cand = max(left,right) + 1
            else:
                cand = left + right + 1
            ans = max(ans,cand)
        return ans