class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        # seen = {}
        # for i in range(len(numbers)):
        #     if target - numbers[i] in seen:
        #         return [seen[target - numbers[i]] + 1, i + 1]
        #     seen[numbers[i]] = i

        p1, p2 = 0, len(numbers) - 1
        while p1 < p2:
            if numbers[p1] + numbers[p2] == target:
                return [p1 + 1, p2 + 1]
            elif numbers[p1] + numbers[p2] < target:
                p1 += 1
            else:
                p2 -= 1
        