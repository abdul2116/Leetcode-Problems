from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(maxsize=None)
        def dfs(i, j, diff):
            # diff = letters produced by s1 - letters produced by s2
            if i == n and j == m:
                return diff == 0

            if diff == 0:
                # s1 digit run: try reading 1, 2, or 3 digits as a number
                if i < n and s1[i].isdigit():
                    num = 0
                    for k in range(i, min(i + 3, n)):
                        if not s1[k].isdigit():
                            break
                        num = num * 10 + int(s1[k])
                        if dfs(k + 1, j, num):
                            return True
                    return False
                # s2 digit run
                if j < m and s2[j].isdigit():
                    num = 0
                    for k in range(j, min(j + 3, m)):
                        if not s2[k].isdigit():
                            break
                        num = num * 10 + int(s2[k])
                        if dfs(i, k + 1, -num):
                            return True
                    return False
                # both are real letters: they must be equal
                if i < n and j < m and s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)
                return False

            if diff > 0:
                # s1 is ahead, so only s2 moves
                if j == m:
                    return False
                if s2[j].isdigit():
                    num = 0
                    for k in range(j, min(j + 3, m)):
                        if not s2[k].isdigit():
                            break
                        num = num * 10 + int(s2[k])
                        if dfs(i, k + 1, diff - num):
                            return True
                    return False
                return dfs(i, j + 1, diff - 1)

            # diff < 0: s2 is ahead, so only s1 moves
            if i == n:
                return False
            if s1[i].isdigit():
                num = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        return True
                return False
            return dfs(i + 1, j, diff + 1)

        return dfs(0, 0, 0)
        