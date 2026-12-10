class Solution(object):
    def totalFruit(self, fruits):
        a=set()
        n=len(fruits)
        l=0
        r=0
        maxlen=0
        leng=0
        map={}
        while(r<n):
            map[fruits[r]]=map.get(fruits[r],0)+1
            if len(map)>2:
                map[fruits[l]]-=1
                if map[fruits[l]]==0:
                    del map[fruits[l]]
                l=l+1
            maxlen=max(maxlen,r-l+1)
            r=r+1
        return maxlen
