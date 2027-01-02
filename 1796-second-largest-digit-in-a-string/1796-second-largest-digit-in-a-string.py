class Solution:
    def secondHighest(self, s: str) -> int:
        first = -1
        second = -1

        for i in range(len(s)):
            if s[i].isdigit():
                num = int(s[i])

                if num > first:
                    second = first
                    first = num

                elif num < first and num > second:
                    second = num

        return second