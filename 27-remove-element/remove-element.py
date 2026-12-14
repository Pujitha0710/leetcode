class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        # for i in nums[:]:
        #     if i == val:
        #         nums.remove(i)
        # return len(nums)
        p1, p2 = 0, 0
        while p1 < len(nums):
            if nums[p1] == val:
                p1 += 1
            else:
                nums[p2] = nums[p1]
                p1 += 1
                p2 += 1
        return p2
        