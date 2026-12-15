class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m = len(land)
        n = len(land[0])

        ans = []

        for i in range(m):
            for j in range(n):

                if land[i][j] == 1:

                    r1 = i
                    c1 = j

                    c2 = j
                    while c2 + 1 < n and land[i][c2 + 1] == 1:
                        c2 += 1

                    r2 = i
                    while r2 + 1 < m and land[r2 + 1][j] == 1:
                        r2 += 1

                    ans.append([r1, c1, r2, c2])

                    for x in range(r1, r2 + 1):
                        for y in range(c1, c2 + 1):
                            land[x][y] = 0

        return ans
