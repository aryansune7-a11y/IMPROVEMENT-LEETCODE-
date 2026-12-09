class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:

        mp = {}

        for old, new in mappings:
            if old not in mp:
                mp[old] = set()

            mp[old].add(new)

        n = len(sub)

        for i in range(len(s) - n + 1):

            found = True

            for j in range(n):

                if s[i + j] == sub[j]:
                    continue

                if s[i + j] not in mp.get(sub[j], set()):
                    found = False
                    break

            if found:
                return True

        return False