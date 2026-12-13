class Solution {
public:
    int maxDepth(string s) {
        int maxlen=0;
        int count=0;
        for (char x : s){
            if(x=='('){
                count++;
                maxlen=max(maxlen,count);
            }
            else if(x==')'){
                count--;
            }
        }
        return maxlen;
    }
};