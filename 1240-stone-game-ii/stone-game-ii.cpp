class Solution {
public:
    int stoneGameII(vector<int>& piles) {
        int n=piles.size();
        vector<int> suf(n+1,0);
        for(int i=n-1;i>=0;i--) suf[i]=suf[i+1]+piles[i];
        vector<vector<int>> memo(n+1, vector<int>(n+2,-1));
        function<int(int,int)> dfs=[&](int i,int m)->int{
            if(i>=n) return 0;
            if(2*m>=n-i) return suf[i];
            int &res=memo[i][m];
            if(res!=-1) return res;
            res=0;
            for(int x=1;x<=2*m && i+x<=n;x++){
                int nm=max(m,x);
                int cur=(suf[i]-suf[i+x]) + (suf[i+x]-dfs(i+x,nm));
                // cur = taken + (remaining total after - opponent gets from there)
                res=max(res,cur);
            }
            return res;
        };
        return dfs(0,1);
    }
};