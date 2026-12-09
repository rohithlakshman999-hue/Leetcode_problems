class Solution(object):
    def candy(self, ratings):
        n=len(ratings)
        left=[1]*n
        for i in range(1,n):
            if ratings[i]>ratings[i-1]:
                left[i]=left[i-1]+1
            else:
                left[i]=1
        
        cur=1
        right=1
        sum=left[n-1]
        for i in range(n-2,-1,-1):
            if ratings[i]>ratings[i+1]:
                cur=cur+1
            else:
                cur=1
            sum=sum+max(left[i],cur)
        return sum
        