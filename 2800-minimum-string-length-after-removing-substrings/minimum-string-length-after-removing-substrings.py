class Solution(object):
    def minLength(self, s):
        ans=[]
        for x in s:
            if ans and ((ans[-1]=='A'and x=='B') or (ans[-1]=='C' and x=='D')):
                ans.pop()
            else:
                ans.append(x)
        return len(ans)