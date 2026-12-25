class Solution:
    def stoneGameIII(self, stoneValue) -> str:
        n=len(stoneValue)
        dp=[0]*(n+4)
        s=0
        for i in range(n-1,-1,-1):
            s+=stoneValue[i]
            best=-10**18
            take=0
            for k in range(1,4):
                if i+k>n: break
                take+=stoneValue[i+k-1]
                best=max(best, take-dp[i+k])
            dp[i]=best
        return 'Alice' if dp[0]>0 else ('Bob' if dp[0]<0 else 'Tie')
