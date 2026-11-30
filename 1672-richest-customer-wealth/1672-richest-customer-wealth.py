class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        l=[]
        for i in accounts:
            k=0
            for j in i:
                k+=j
            l.append(k)
        return max(l)