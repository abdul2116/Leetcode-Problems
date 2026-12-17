class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        pref = [1]*n
        suff = [1]*n
        pref[1] = 2
        suff[n-2] = 2
        ans = max(pref)
        for i in range(2,n):
            if nums[i]-nums[i-1] == nums[i-1] - nums[i-2]:
                pref[i] = pref[i-1]+1
            else:
                pref[i] = 2
        for j in range(n-3,-1,-1):
            if nums[j+1] - nums[j] == nums[j+2] - nums[j+1]:
                suff[j] = suff[j+1] + 1
            else:
                suff[j] = 2
        for i in range(n):
            left = pref[i-1] if i>0 else 0 
            right = suff[i+1] if i<n-1 else 0 
            cand = max(left,right) + 1

            if 0 < i < n-1 and (nums[i+1]-nums[i-1])%2 == 0:
                d = (nums[i+1]-nums[i-1]) // 2
                L = pref[i-1] if (i==1 or nums[i-1]-nums[i-2]==d) else 1
                R = suff[i+1] if (i==n-2 or nums[i+2]-nums[i+1] == d) else 1
                cand = max(cand,L+R+1)
            ans = max(cand,ans)
        return ans
            