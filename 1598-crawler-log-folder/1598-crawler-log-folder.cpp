class Solution {
public:
    int minOperations(vector<string>& logs) {
        vector<string> stack;
        for (string log:logs){
            if (log=="../"){
                if(!stack.empty()){
                    stack.pop_back();
                }
            }
            else if(log!="./"){
                stack.push_back(log);
            }
        }
        return stack.size();
    }
};