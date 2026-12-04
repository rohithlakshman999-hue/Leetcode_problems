class Solution {
public:
    int minGroups(vector<vector<int>>& intervals) {
        vector<int> a;
        vector<int> b;
        for(int i=0;i<intervals.size();i++){
            a.push_back(intervals[i][0]);
            b.push_back(intervals[i][1]);
        }
        sort(a.begin(),a.end());
        sort(b.begin(),b.end());
        int n=a.size();
        int i=0;
        int j=0;
        int mcount=0;
        int count=0;
        while(i<n){
            if(a[i]<=b[j]){
                count++;
                i+=1;
            }
            else{
                count--;
                j+=1;
            }
            mcount=max(mcount,count);
        }
        return mcount;
    }
};