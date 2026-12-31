class Solution:
    def stoneGameVIII(self, stones: list[int]) -> int:
        n=len(stones)
        pref=[0]*(n+1)
        for i,v in enumerate(stones):
            pref[i+1]=pref[i]+v
        # dp[n]=0, V[k]=pref[k]-dp[k]; suffix max of V
        best=pref[n]  # V[n]
        # we need suffix max from current i+1 while iterating down; maintain best = max V[k] for k>i
        ans=best  # for n==2 etc will update logic below generically using stored suffixes
        suf=[0]*(n+2)
        suf[n]=pref[n]
        for i in range(n-1,0,-1):
            # dp[i]=suf[i+1] where suf[k]=max_{>=k} V
            dpi=suf[i+1]
            vi=pref[i]-dpi
            suf[i]=vi if vi>suf[i+1] else suf[i+1]
        return suf[2] if n>=2 else 0
