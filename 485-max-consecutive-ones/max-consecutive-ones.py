class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        p1, p2 = 0, 0
        maxi = 0
        while p2 < len(nums):
            if nums[p2] == 0:
                p1 = p2 + 1
            p2 += 1
            maxi = max(maxi, abs(p2 - p1))
        return maxi        