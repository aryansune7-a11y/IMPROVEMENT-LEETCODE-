class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:

        def sum_max(arr):
            n = len(arr)
            stack = []
            ans = 0

            for i in range(n + 1):

                while stack and (i == n or arr[stack[-1]] < arr[i]):

                    j = stack.pop()

                    left = j - (stack[-1] if stack else -1)
                    right = i - j

                    ans += arr[j] * left * right

                stack.append(i)

            return ans

        return sum_max(nums) + sum_max([-x for x in nums])
