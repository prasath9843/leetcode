class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        l=set(nums)
        for i in l:
            k=nums.count(i)
            if k>2:
                p=k-2
                for j in range(p):
                    nums.remove(i)
        return len(nums)