class Solution {
    public int findCenter(int[][] edges) {
        int n=edges.length+1;
        int [] d=new int[n+1];
        for(int i=0;i<edges.length;i++){
            int x=edges[i][0];
            int y=edges[i][1];
            d[x]++;
            d[y]++;

        }
        for(int i=1;i<=n;i++){
            if(d[i]==n-1){
                return i;
            }
        }
        return -1;
    }
}