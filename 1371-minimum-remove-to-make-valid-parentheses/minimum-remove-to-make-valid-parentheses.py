class Solution(object):
    def minRemoveToMakeValid(self, s):
        stack=[]
        remove=set()
        for i in range(len(s)):
            if s[i]=='(':
                stack.append(i)
            elif s[i]==')':
                if stack:
                    stack.pop()
                else:
                    remove.add(i)
        for i in stack:
            remove.add(i)
        ans=""
        for i in range(len(s)):
            if i not in remove:
                ans+=s[i]
        return ans