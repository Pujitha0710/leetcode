from collections import Counter
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq = Counter(nums)
        for element, value in freq.items():
            if value > (len(nums)//2):
                return element