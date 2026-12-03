class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        s = 0
        m = float('inf')

        for right in range(len(nums)):
            s += nums[right]

            while s >= target:
                m = min(m, right - left + 1)
                s -= nums[left]
                left += 1

        return 0 if m == float('inf') else m