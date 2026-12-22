from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = sorted(Counter(s).values())
        d = len(freq)
        if d<=k:
            return 0
        return sum(freq[:d-k])