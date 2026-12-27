class Solution:
    def numSquares(self, n: int) -> int:
        dp=[10**9]*(n+1); dp[0]=0
        sq=[i*i for i in range(1,int(n**0.5)+1)]
        for x in range(1,n+1):
            for s in sq:
                if s>x: break
                dp[x]=min(dp[x],dp[x-s]+1)
        return dp[n]