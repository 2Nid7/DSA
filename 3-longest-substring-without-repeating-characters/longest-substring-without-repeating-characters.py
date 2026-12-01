class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dct={}
        l,r=0,0
        n_l=r
        max_length=0
        n=len(s)
        while r<n:
            if s[r] not in dct:
                dct[s[r]]=r
            else:
                if dct[s[r]]>=l:
                    l=dct[s[r]]+1
                dct[s[r]]=r
            n_l=r-l+1
            max_length=max(max_length,n_l)
            r+=1
        return max_length 

        