class Solution(object):
    def makeGood(self, s):
        ans=[]
        for x in s:
            if ans and ans[-1]!=x and ans[-1].lower()==x.lower():
                ans.pop()
            else:
                ans.append(x)
        return "".join(ans)