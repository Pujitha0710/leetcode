class Solution:
    def reverse(self, n: int) -> int:
        negative = n < 0
        n = abs(n)
        ans = 0
        limit = (1 << 31) if negative else (1 << 31) - 1
        while n > 0:
            t = n % 10
            n //= 10
            if ans > limit // 10 or (ans == limit // 10 and t > limit % 10):
                return 0
            ans = ans * 10 + t
        return -ans if negative else ans