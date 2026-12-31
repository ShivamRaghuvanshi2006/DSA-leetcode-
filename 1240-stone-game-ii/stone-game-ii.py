class Solution:
    def stoneGameII(self, piles: list[int]) -> int:
        n=len(piles)
        suf=[0]*(n+1)
        for i in range(n-1,-1,-1):
            suf[i]=suf[i+1]+piles[i]
        from functools import lru_cache
        @lru_cache(maxsize=None)
        def dp(i,m):
            if i>=n:
                return 0
            if i+2*m>=n:
                return suf[i]
            best=0
            for x in range(1,2*m+1):
                val=suf[i]-dp(i+x,max(m,x))
                if val>best:
                    best=val
            return best
        return dp(0,1)
