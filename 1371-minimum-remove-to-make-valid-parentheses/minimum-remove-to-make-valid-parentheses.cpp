class Solution {
public:
    string minRemoveToMakeValid(string s) {
        vector<int> stack;
        set<int> remove;
        for(int i=0;i<s.length();i++){
            if (s[i]=='('){
                stack.push_back(i);
            }
            else if(s[i]==')'){
                if (!stack.empty()){
                    stack.pop_back();
                }
                else{
                    remove.insert(i);
                }
            }
        }
        for(int i:stack){
            remove.insert(i);
        }
        string ans="";
        for(int i=0;i<s.length();i++){
            if(remove.find(i)==remove.end()){
                ans+=s[i];
            }
        }
        return ans;
    }
};