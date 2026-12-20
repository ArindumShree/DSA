class Solution:
    def maxArea(self, height: list[int]) -> int:
        n=len(height)
        l,r=0,n-1
        ans=0
        while l<r:
            curr=(r-l)*min(height[l],height[r])
            ans=max(ans,curr)
            if height[l]<height[r]:
                l+=1
            else:
                r-=1
        return ans