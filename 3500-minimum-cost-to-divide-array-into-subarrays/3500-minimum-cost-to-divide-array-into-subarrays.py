from collections import deque
from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:

        n = len(nums)

        P = []
        C = []

        s1 = 0
        s2 = 0

        for i in range(n):
            s1 += nums[i]
            s2 += cost[i]

            P.append(s1)
            C.append(s2)

        total = s2

        q = deque()
        q.append((0, 0))

        dp = [0] * (n + 1)

        for r in range(n):

            x = P[r]

            while len(q) >= 2:
                m1, b1 = q[0]
                m2, b2 = q[1]

                if m1 * x + b1 >= m2 * x + b2:
                    q.popleft()
                else:
                    break

            m, b = q[0]

            dp[r + 1] = x * C[r] + m * x + b

            if r < n - 1:

                new_m = -C[r]
                new_b = dp[r + 1] + k * (total - C[r])

                while len(q) >= 2:

                    m1, b1 = q[-2]
                    m2, b2 = q[-1]

                    if ((b2 - b1) * (m2 - new_m)
                        >= (new_b - b2) * (m1 - m2)):

                        q.pop()
                    else:
                        break

                q.append((new_m, new_b))

        return dp[n] + k * total