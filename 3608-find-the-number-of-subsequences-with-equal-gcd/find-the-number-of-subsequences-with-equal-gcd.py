from typing import List
import math
class Solution:
    def subsequencePairCount(self, nums: List[int]) -> int:
        MOD=10**9+7
        import numpy as np
        MAXV=200
        dp=np.zeros((MAXV+1,MAXV+1),dtype=np.int64)
        dp[0,0]=1
        for x in nums:
            groups={}
            for g in range(MAXV+1):
                ng=x if g==0 else math.gcd(g,x)
                groups.setdefault(ng,[]).append(g)
            base=dp.copy()
            ndp=dp.copy()
            for ng, idx in groups.items():
                s=base[idx,:].sum(axis=0)%MOD
                ndp[ng,:]=(ndp[ng,:]+s)%MOD
                s2=base[:,idx].sum(axis=1)%MOD
                ndp[:,ng]=(ndp[:,ng]+s2)%MOD
            dp=ndp%MOD
        ans=0
        for g in range(1,MAXV+1):
            ans=(ans+int(dp[g,g]))%MOD
        return ans
