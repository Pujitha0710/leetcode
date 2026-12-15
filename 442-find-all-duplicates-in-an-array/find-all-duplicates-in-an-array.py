from collections import Counter
class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        f = Counter(nums)
        ans = [x for x, y in f.items() if y > 1]   
        return ans     