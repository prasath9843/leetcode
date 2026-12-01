class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        s=set(nums)
        l=[]
        for i in s:
            l.append([nums.count(i),i])
        l.sort(reverse=True)
        print(l)
        p=[]
        for i in l:
            p.append(i[-1])
        if p==[]:
            return nums
        else:
            return p[:k]