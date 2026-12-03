class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        r,l=0,0
        dct={}
        length=0
        max_len=0
        n=len(fruits)
        while r<n:
            dct[fruits[r]]=dct.get(fruits[r],0)+1
            while len(dct)>2:
                dct[fruits[l]]-=1
                if dct[fruits[l]]==0:
                    del dct[fruits[l]]
                l+=1
            length=r-l+1
            max_len=max(length,max_len)
            r+=1
        return max_len




        