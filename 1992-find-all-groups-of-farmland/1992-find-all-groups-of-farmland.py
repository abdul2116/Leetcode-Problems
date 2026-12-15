class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        res = []
        m,n = len(land) , len(land[0])
        for i in range(m):
            for j in range(n):
                if land[i][j] == 0:
                    continue
                if (i > 0 and land[i-1][j] == 1) or (j > 0 and land[i][j-1] == 1):
                    continue
                else:
                    r2 = i
                    while r2+1 < m and land[r2+1][j] == 1:
                        r2+=1
                    c2 = j
                    while c2+1 < n and land[i][c2+1] == 1:
                        c2+=1
                    res.append([i,j,r2,c2])
        return res
                
                
                    