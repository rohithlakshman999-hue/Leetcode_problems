class Solution {
public:
    int candy(vector<int>& ratings) {
        int n=ratings.size();
        vector<int> left(n, 1);
        for(int i=1;i<n;i++){
            if(ratings[i]>ratings[i-1]){
                left[i]=left[i-1]+1;
            }
            else{
                left[i]=1;
            }
        }
        int sum=left[n-1];
        int cur=1;
        int right=1;                                          //this is to reduce the space complexity//
        for(int i=n-2;i>=0;i--){
            if(ratings[i]>ratings[i+1]){
                cur++;
            }
            else{
                cur=1;
            }
            sum=sum+max(left[i],cur);
        }
        return sum;
    }
};