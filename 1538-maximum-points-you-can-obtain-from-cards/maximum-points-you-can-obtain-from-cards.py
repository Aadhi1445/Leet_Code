class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        # sum1=0
        # sum2=0
        total=sum(cardPoints[:k])
        ans=total
        for i in range(k):
            total-=(cardPoints[k-i-1])
            total+=(cardPoints[len(cardPoints)-1-i])
            ans=max(total,ans)
        return ans
        # return max(sum(cardPoints[:k]),sum(cardPoints[-1:-k-1:-1]))
        