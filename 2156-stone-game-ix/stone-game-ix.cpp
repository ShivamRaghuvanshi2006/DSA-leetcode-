class Solution {
public:
    bool stoneGameIX(vector<int>& stones) {
        long long cnt[3]={0,0,0};
        for(int s:stones) cnt[s%3]++;
        if(cnt[1]==0 || cnt[2]==0){
            return (cnt[0]%2==1) && (cnt[1]+cnt[2]>=3);
        }
        if(cnt[0]%2==0) return true;
        return llabs(cnt[1]-cnt[2])>2;
    }
};