
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        d = {}

        for i in range(len(numbers)):
            k = target - numbers[i]

            if k in d:
                return [d[k] + 1, i + 1]

            d[numbers[i]] = i
