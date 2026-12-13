class Solution(object):
    def maxDepth(self, s):
        maxlen=0
        count=0
        for i in range(len(s)):
            if s[i]=="(":
                count+=1
                maxlen=max(maxlen,count)
            elif s[i]==")":
                count-=1
        return maxlen