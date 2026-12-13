class Solution:
    def replaceDigits(self, s: str) -> str:
        chars = list(s)
        for i in range(1,len(chars),2):
            pos = ord(chars[i-1]) - ord('a')
            amt = ord(chars[i]) - ord('0')
            chars[i] = chr(pos+amt+ord('a'))
        return "".join(chars)

