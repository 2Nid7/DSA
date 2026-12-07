class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        r,l=0,0
        m_l=0
        m_f=0
        dt={}
        n=len(s)
        while r<n:
            dt[s[r]]=dt.get(s[r],0)+1
            m_f=max(m_f,max(dt.values()))
            while (r-l+1)-m_f>k:
                dt[s[l]]=dt[s[l]]-1
                m_f=max(m_f,max(dt.values()))
                l+=1
            if (r-l+1)-m_f<=k:
                m_l=max(m_l,r-l+1)
            r+=1
        return m_l 


        
