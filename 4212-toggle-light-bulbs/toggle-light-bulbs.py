class Solution(object):
    def toggleLightBulbs(self, bulbs):
        freq=[0]*101
        res=[]
        for i in range(len(bulbs)):
            freq[bulbs[i]]+=1
        for i in range (1,101):
            if freq[i]%2==1:
                res.append(i)
        res.sort()
        return res
