class Solution:
    def numDecodings(self, s: str) -> int:
        MOD=10**9+7
        n=len(s); dp=[0]*(n+1); dp[0]=1
        def one(ch): return 9 if ch=='*' else (0 if ch=='0' else 1)
        def two(a,b):
            if a=='*' and b=='*': return 15
            if a=='*': return 2 if b<='6' else 1
            if b=='*': return 9 if a=='1' else (6 if a=='2' else 0)
            v=int(a)*10+int(b); return 1 if 10<=v<=26 else 0
        for i in range(1,n+1):
            dp[i]+=one(s[i-1])*dp[i-1]
            if i>=2: dp[i]+=two(s[i-2],s[i-1])*dp[i-2]
            dp[i]%=MOD
        return dp[n]
