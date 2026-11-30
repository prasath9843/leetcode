class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        s=str(n)
        m=1
        a=0
        for i in s:
            m=int(i)*m
        for i in s:
            a=int(i)+a
        return m-a