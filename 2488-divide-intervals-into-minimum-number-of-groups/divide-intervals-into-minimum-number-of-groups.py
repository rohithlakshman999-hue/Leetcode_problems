class Solution(object):
    def minGroups(self, intervals):
        a=[]
        b=[]
        for i in range(len(intervals)):
            a.append(intervals[i][0])
            b.append(intervals[i][1])
        a.sort()
        b.sort()
        n=len(a)
        i=0
        j=0
        count=0
        mcount=0
        while i<n:
            if a[i]<=b[j]:
                count=count+1
                i=i+1
            else:
                count=count-1
                j=j+1
            mcount=max(mcount,count)
        return mcount
        