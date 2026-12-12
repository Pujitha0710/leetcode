class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # # method 1
        # for i in range(len(nums)):
        #     for j in range(len(nums)):
        #         if i != j:
        #             if nums[i] + nums[j] == target:
        #                 return [i, j]
        # # method 2 (does not return indices properly)
        # p1, p2 = 0, len(nums) - 1
        # num = sorted(nums)
        # while p1 < p2:
        #     if num[p1] + num[p2] == target:
        #         return [nums.index(num[p1]), nums.index(num[p2])]
        #     elif num[p1] + num[p2] > target:
        #         p2 -= 1
        #     else:
        #         p1 += 1
        # method 3
        seen = {}
        for i in range(len(nums)):
            need = target - nums[i]
            if need in seen:
                return[seen[need], i]
            seen[nums[i]] = i