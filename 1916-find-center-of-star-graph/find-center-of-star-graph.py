class Solution(object):
    def findCenter(self, edges):
        n=len(edges)+1
        d=[0]*(n+1)
        for i in range(len(edges)):
            x=edges[i][0]
            y=edges[i][1]

            d[x]+=1
            d[y]+=1
        for i in range(1,n+1):
            if d[i]==n-1:
                return i
        return -1