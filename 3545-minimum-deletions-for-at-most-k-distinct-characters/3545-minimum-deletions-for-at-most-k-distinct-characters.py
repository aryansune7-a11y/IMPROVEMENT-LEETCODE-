class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        listt = {}

        for i in range(len(s)):
            if s[i] in listt:
                listt[s[i]] += 1
            else:
                listt[s[i]] = 1

        if len(listt) <= k:
            return 0

        freq = sorted(listt.values())

        ans = 0
        remove = len(listt) - k

        for i in range(remove):
            ans += freq[i]

        return ans
