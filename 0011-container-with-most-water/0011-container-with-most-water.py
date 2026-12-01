class Solution:
    def maxArea(self, height: list[int]) -> int:
        l=0
        r=len(height)-1
        maximum=0
        while l<r:
            area=(r-l)*min(height[r],height[l])
            maximum=max(maximum,area)
            if height[l]<height[r]:
                l+=1
            else:
                r-=1
        return maximum