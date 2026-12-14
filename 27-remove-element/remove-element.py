class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        # ans = []
        # for i in nums:
        #     if i != val:
        #         ans.append(i)
        # a = len(ans)
        # for _ in range(len(nums) - len(ans)):
        #     ans.append('_')
        # return ''.join(f'{a}, nums = {ans}')
        for i in nums[:]:
            if i == val:
                nums.remove(i)
        return len(nums)
        