class Solution(object):
    def rotateTheBox(self, arr):
        n=len(arr)
        m=len(arr[0])
        for i in range(n):
            empty=m-1
            for j in range(m-1,-1,-1):
                if(arr[i][j]=='*'):
                    empty=j-1
                elif arr[i][j]=='#':
                    arr[i][j],arr[i][empty]=arr[i][empty],arr[i][j]
                    empty-=1

        ans=[['.']*n for _ in range(m)]
        for i in range(n):
            for j in range(m):
                ans[j][n-i-1]=arr[i][j]

        return ans
