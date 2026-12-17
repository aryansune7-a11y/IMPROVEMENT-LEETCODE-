class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        diff = []
        for i in range(n - 1):
            diff.append(nums[i + 1] - nums[i])

        m = len(diff)

        left = [1] * m
        right = [1] * m

        for i in range(1, m):
            if diff[i] == diff[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(m - 2, -1, -1):
            if diff[i] == diff[i + 1]:
                right[i] = right[i + 1] + 1

        ans = min(n, max(left) + 2)

        for i in range(m - 1):

            total = diff[i] + diff[i + 1]

            if total % 2 != 0:
                continue

            d = total // 2

            l = 0
            r = 0

            if i > 0 and diff[i - 1] == d:
                l = left[i - 1]

            if i + 2 < m and diff[i + 2] == d:
                r = right[i + 2]

            ans = max(ans, l + 2 + r + 1)

        return ans
