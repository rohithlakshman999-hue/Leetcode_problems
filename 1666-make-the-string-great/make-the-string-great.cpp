class Solution {
public:
    string makeGood(string s) {
        string ans="";
        for (char x : s){
            if(!ans.empty() && ans.back()!=x && tolower(ans.back())==tolower(x)){
                ans.pop_back();
            }
            else{
                ans.push_back(x);
            }
        }
        return ans;
    }
};