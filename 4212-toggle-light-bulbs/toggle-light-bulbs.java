class Solution {
    public List<Integer> toggleLightBulbs(List<Integer> bulbs) {
        int[] freq=new int[101];
        List<Integer> res=new ArrayList<>();
        int n=bulbs.size();
        for (int i=0;i<n;i++){
            freq[bulbs.get(i)]++;
        }
        for(int i=1;i<101;i++){
            if (freq[i]%2==1){
                res.add(i);
            }
        }
        return res;
    }
}