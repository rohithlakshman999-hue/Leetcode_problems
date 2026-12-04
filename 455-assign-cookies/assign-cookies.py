class Solution(object):
    def findContentChildren(self, g, s):
        n=len(g)
        m=len(s)
        g.sort()
        s.sort()
        l=0
        r=0
        while l<m and r<n:
            if g[r]<=s[l]:
                r=r+1
            l=l+1
        return r