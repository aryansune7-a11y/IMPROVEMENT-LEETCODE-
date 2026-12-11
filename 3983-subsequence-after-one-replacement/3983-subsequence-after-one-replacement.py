class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        
        pref = [-1] * (n + 1)
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                pref[i + 1] = m + 1
            else:
                pref[i + 1] = j
                j += 1
                
        if pref[n] < m:
            return True
            
        suff = [m] * (n + 1)
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                suff[i] = -2
            else:
                suff[i] = j
                j -= 1
        for k in range(n):
            if pref[k] + 1 < suff[k + 1]:
                return True
                
        return False