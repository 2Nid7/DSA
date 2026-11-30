class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        n=len(cardPoints)
        l_sum=sum(cardPoints[:k])
        max_sum=l_sum
        r_sum=0
        r_idx=n-1
        for i in range(k-1,-1,-1):
            l_sum-=cardPoints[i]
            r_sum+=cardPoints[r_idx]
            r_idx-=1
            max_sum=max(max_sum,l_sum+r_sum)
        return max_sum
        
