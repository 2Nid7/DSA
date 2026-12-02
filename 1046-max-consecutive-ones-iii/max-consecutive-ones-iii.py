class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        n=len(nums)
        r,l=0,0
        max_length,length=0,0
        zeros=0
        while r<n:
            if nums[r]==0:
                zeros+=1
            if zeros>k:
                if nums[l]==0:
                    zeros-=1
                l=l+1
            if zeros<=k:
                length=r-l+1
                max_length=max(max_length,length)
            r+=1
        return max_length
        
