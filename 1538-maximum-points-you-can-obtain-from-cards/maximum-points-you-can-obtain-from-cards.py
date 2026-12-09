class Solution(object):
    def maxScore(self, cardPoints, k):
        n=len(cardPoints)
        lsum=0
        maxsum=0
        for i in range(k):
            lsum=lsum+cardPoints[i]
            maxsum=lsum

        rlen=n-1
        rsum=0
        for i in range(k-1,-1,-1):
            lsum=lsum-cardPoints[i]
            rsum=rsum+cardPoints[rlen]
            rlen=rlen-1
            maxsum=max(maxsum,lsum+rsum)
        return maxsum
