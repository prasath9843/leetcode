class Solution:
    def firstUniqChar(self, s: str) -> int:
        k=0
        for i in s:
            if s.count(i)==1:
                k=1
                return s.index(i)
        if k==0:
            return -1