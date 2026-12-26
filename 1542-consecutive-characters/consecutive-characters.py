class Solution:
    def maxPower(self, s: str) -> int:
        if len(s) == 0:
            return 0
        p1, p2 = 0, 1
        maxi = 1
        while p2 < len(s):
            if s[p1] != s[p2]:
                p1 = p2
            p2 += 1
            maxi = max(maxi, p2 - p1)
        return maxi
        