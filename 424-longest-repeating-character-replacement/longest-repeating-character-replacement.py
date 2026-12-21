class Solution(object):
    def characterReplacement(self, s, k):
        mp = [0] * 26
        l = r = maxf = maxl = 0
    
        while r < len(s):
            mp[ord(s[r]) - ord('A')] += 1
            maxf = max(maxf, mp[ord(s[r]) - ord('A')])
        
            while (r - l + 1) - maxf > k:
                mp[ord(s[l]) - ord('A')] -= 1
                l += 1
            
            maxl = max(maxl, r - l + 1)
            r += 1
        
        return maxl
