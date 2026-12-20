class Solution(object):
    def calculateScore(self, word, chars, limits):
        n=len(word)
        m=len(chars)
        freq={}
        count=0
        mp={}
        for i in range(m):
            mp[chars[i]]=limits[i]
        
        for x in word:
            if x in mp:
                freq[x]=freq.get(x,0)+1
                if freq[x]<=mp[x]:
                    count+=1
        
        return count
