class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        from functools import lru_cache

        n = len(s1)
        m = len(s2)

        @lru_cache(None)
        def solve(i, j, diff):

            if i == n and j == m:
                return diff == 0

            if i < n and s1[i].isdigit():

                num = 0

                while i < n and s1[i].isdigit():
                    num = num * 10 + int(s1[i])
                    i += 1

                    if solve(i, j, diff + num):
                        return True

                return False

            if j < m and s2[j].isdigit():

                num = 0

                while j < m and s2[j].isdigit():
                    num = num * 10 + int(s2[j])
                    j += 1

                    if solve(i, j, diff - num):
                        return True

                return False

            if diff == 0:

                if i < n and j < m and s1[i] == s2[j]:
                    return solve(i + 1, j + 1, 0)

            elif diff > 0:

                if j < m and s2[j].isalpha():
                    return solve(i, j + 1, diff - 1)

            else:

                if i < n and s1[i].isalpha():
                    return solve(i + 1, j, diff + 1)

            return False

        return solve(0, 0, 0)