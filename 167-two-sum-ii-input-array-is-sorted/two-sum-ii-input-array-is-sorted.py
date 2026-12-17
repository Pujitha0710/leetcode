class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        seen = {}
        for i in range(len(numbers)):
            if target - numbers[i] in seen:
                return [seen[target - numbers[i]] + 1, i + 1]
            seen[numbers[i]] = i
        