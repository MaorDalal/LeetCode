class Solution:
    def maxArea(self, height: List[int]) -> int:
        l=0
        r=len(height)-1
        maxarea=-1 # will update in the first time
        while l<r:
            area=(r-l) * (min(height[l],height[r]))
            if maxarea<area:
                maxarea=area
            if height[l]<height[r]: # moving the shorter height
                l+=1
            elif height[l]>=height[r]:
                r-=1
        return maxarea
            
            
        