class Solution:
    def maxArea(self, height: list[int]) -> int:
        left=0 
        right=len(height)-1
        area=min(height[left],height[right])*(right-left)
        while right>left:
            if height[right]>height[left]:
                left+=1 
            else:
                right-=1
            area=max(area,min(height[left],height[right])*(right-left))
            if area >=max(height[left:right+1])*(right-left):
                return area
        
            
                

            
        