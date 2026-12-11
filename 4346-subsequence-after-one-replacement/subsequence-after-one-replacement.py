class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        matched_0 = 0  
        matched_1 = 0  
        for ch in t:
            if matched_1 < n and s[matched_1] == ch:
                matched_1 += 1
            if matched_0 < n:
                matched_1 = max(matched_1, matched_0 + 1)
                if s[matched_0] == ch:
                    matched_0 += 1
        return matched_1 == n