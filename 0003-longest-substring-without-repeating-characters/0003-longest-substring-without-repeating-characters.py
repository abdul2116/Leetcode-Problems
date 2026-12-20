class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        curr = ""
        best = 0
        for ch in s:
            while ch in curr:
                curr = curr[1:]
            curr += ch
            best = max(best,len(curr))
        return best            
                
        