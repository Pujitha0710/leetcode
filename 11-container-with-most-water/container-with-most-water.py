class Solution:
    def maxArea(self, height: list[int]) -> int:
        p1, p2 = 0, len(height) - 1
        maxi = 0
        while p1 < p2:
            a = min(height[p1], height[p2])
            ans = a * (p2 - p1)
            maxi = max(ans, maxi)
            if height[p1] < height[p2]:
                p1 += 1
            else:
                p2 -= 1
        return maxi
        