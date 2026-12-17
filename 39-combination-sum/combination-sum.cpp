class Solution {
public:
    vector<vector<int>> res;
    void sum(int i ,vector<int>& candidates ,vector<int>& cur,int total,int target){
        if(total==target){
            res.push_back(cur);
            return ;
        }
        if(i>=candidates.size()||total>target){
            return ;
        }
        cur.push_back(candidates[i]);
        sum(i,candidates,cur,total+candidates[i],target);
        cur.pop_back();
        sum(i+1,candidates,cur,total,target);
     }
public:
    vector<vector<int>> combinationSum(vector<int>& candidates, int target) {
        vector<int> curr;
        sum(0,candidates,curr,0,target);
        return res;
    }
};