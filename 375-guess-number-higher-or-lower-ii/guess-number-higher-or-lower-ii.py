class Solution:
    def getMoneyAmount(self, n: int) -> int:
        from functools import lru_cache
        @lru_cache(None)
        def dp(lo,hi):
            if lo>=hi: return 0
            ans=10**18
            for x in range(lo,hi+1):
                ans=min(ans,x+max(dp(lo,x-1),dp(x+1,hi)))
            return ans
        return dp(1,n)
