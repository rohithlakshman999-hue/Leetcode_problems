class Solution(object):
    def removeDuplicates(self, s):
        ans=[]
        for x in s:
            if ans and ans[-1]==x:
                ans.pop()
            else:
                ans.append(x)
        return "".join(ans)