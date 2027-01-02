class Solution:
    def secondHighest(self, s: str) -> int:
        first = second = -1
        for ch in s:
            if '0' <= ch <= '9':
                d = int(ch)
                if d > first:
                    second = first 
                    first = d 
                elif second < d < first:
                    second = d
        return second 



