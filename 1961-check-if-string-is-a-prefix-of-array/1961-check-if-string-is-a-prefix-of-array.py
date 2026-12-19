class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        cur = ""
        for i in range(len(words)):
            cur += words[i]
            if s == cur:
                return True
            elif len(cur) >= len(s):
                return False
        return False
            
            
