class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        new = ""

        for i in range(len(words)):
            new += words[i]

            if new == s:
                return True

            if len(new) >= len(s):
                return False

        return False