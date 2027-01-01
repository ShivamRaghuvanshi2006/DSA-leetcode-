class Solution {
public:
    int stoneGameV(vector<int>& stoneValue) {
        int n=stoneValue.size();
        vector<long long> pref(n+1,0);
        for(int i=0;i<n;i++) pref[i+1]=pref[i]+stoneValue[i];
        auto rangeSum=[&](int l,int r){ return pref[r+1]-pref[l]; };
        vector<vector<int>> memo(n, vector<int>(n,-1));
        function<int(int,int)> dfs=[&](int l,int r)->int{
            if(l>=r) return 0;
            int &res=memo[l][r];
            if(res!=-1) return res;
            res=0;
            for(int m=l;m<r;m++){
                long long left=rangeSum(l,m), right=rangeSum(m+1,r);
                if(left<right) res=max(res,(int)left+dfs(l,m));
                else if(right<left) res=max(res,(int)right+dfs(m+1,r));
                else res=max({res,(int)left+dfs(l,m),(int)right+dfs(m+1,r)});
            }
            return res;
        };
        return dfs(0,n-1);
    }
};