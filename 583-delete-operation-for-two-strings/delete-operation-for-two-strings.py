class Solution:
    def minDistance(self, w1: str, w2: str) -> int:
        m,n=len(w1),len(w2)
        dp=[0]*(n+1)
        for i in range(1,m+1):
            nd=[0]*(n+1)
            for j in range(1,n+1):
                if w1[i-1]==w2[j-1]:
                    nd[j]=dp[j-1]+1
                else:
                    nd[j]=max(dp[j],nd[j-1])
            dp=nd
        lcs=dp[n]
        return m+n-2*lcs
