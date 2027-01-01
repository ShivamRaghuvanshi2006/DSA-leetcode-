class Solution {
public:
    int stoneGameVIII(vector<int>& stones) {
        int n=stones.size();
        vector<long long> pref(n+1,0), F(n+1,0);
        for(int i=0;i<n;i++) pref[i+1]=pref[i]+stones[i];
        long long best=pref[n]-F[n];
        F[n-1]=best;
        for(int i=n-2;i>=1;i--){
            best=max(best, pref[i+1]-F[i+1]);
            F[i]=best;
        }
        long long ans=LLONG_MIN;
        for(int t=2;t<=n;t++){
            long long val=pref[t]-(t<n?F[t]:0);
            ans=max(ans,val);
        }
        return (int)ans;
    }
};