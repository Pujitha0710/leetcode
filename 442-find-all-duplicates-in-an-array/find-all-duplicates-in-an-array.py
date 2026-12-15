from collections import Counter
class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        # f = Counter(nums)
        # ans = [x for x, y in f.items() if y > 1]   
        # return ans   
        ans = []
        for num in nums:
            i = abs(num) - 1
            if nums[i] < 0:
                ans.append(abs(num))
            else:
                nums[i] = -nums[i]
        return ans