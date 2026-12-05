class Solution {
public:
    bool checkZeroOnes(string s) {
        int zero=0;
        int one=0;
        int m_one=0;
        int m_zero=0;
        for (int i=0;i<s.size();i++){
            if(s[i]=='1'){
                one++;
                zero=0;
            }
            else{
                zero++;
                one=0;
            }
            m_one=max(m_one,one);
            m_zero=max(m_zero,zero);
        }
        return m_one>m_zero;
    }
};