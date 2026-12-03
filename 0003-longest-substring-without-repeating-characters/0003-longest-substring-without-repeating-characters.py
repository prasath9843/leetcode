class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        m=0
        l=[]
        for i in s:
            if i not in l:
                l.append(i)
            else:
                l.remove(l[0])
                if i in l:
                    k=l.index(i)
                    for j in range(k+1):
                        l.pop(0)
                l.append(i)
            m=max(len(l),m)
        return m