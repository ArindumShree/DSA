class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        n=len(nums)
        l,r=0,0
        s=0
        ans=float("inf")
        while r<n or s >= target:
            if s<target:
                s+=nums[r]
                r+=1
            else:
                ans=min(ans,r-l)
                s-=nums[l]
                l+=1    
        if ans==float("inf"):
            return 0
        return ans