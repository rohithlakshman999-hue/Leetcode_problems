class Solution(object):
    def clearDigits(self, s):
        ans=[]
        for i in range(len(s)):
            if s[i].isalpha():
                ans.append(s[i])
            if s[i].isnumeric():
                ans.pop()
        return "".join(ans)