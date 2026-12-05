class Solution(object):
    def checkZeroOnes(self, s):
        one=0
        zero=0
        m_one=0
        m_zero=0
        for i in range(len(s)):
            if s[i]=='1':
                one=one+1
                zero=0
            else:
                zero=zero+1
                one=0
            m_one=max(m_one,one)
            m_zero=max(m_zero,zero)
        
        return m_one>m_zero