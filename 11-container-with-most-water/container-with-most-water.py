class Solution:
    def maxArea(self, height: list[int]) -> int:
        left=0
        right=len(height)-1
        result=0
        while left<=right:
            width=right-left
            heightt=min(height[left],height[right])
            area=width*heightt
            result=max(area,result)
            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return result
        # maxi=0
        # for i in range(len(height)-1):
        #     area=0
        #     for j in range(i+1,len(height)):
        #         heightt=min(height[i],height[j])
        #         width=j-i
        #         area=heightt*width
        #         if area>maxi:
        #             maxi=area
        # return maxi
        