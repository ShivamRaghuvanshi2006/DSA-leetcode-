import numpy as np
class Solution:
    def maximumScore(self, nums: list[int], k: int) -> int:
        P=2*k; NEG=-4*10**18
        dp=np.full((3,P+1,3),NEG,dtype=np.int64)
        for b in range(3): dp[b,0,b]=0
        for x in nums:
            old=dp.copy()
            # pick + : balance 0->1,1->2
            cand=old[:,:-1,0:2]+x
            dp[:,1:,1:3]=np.maximum(dp[:,1:,1:3],cand)
            # pick - : balance 1->0,2->1
            cand=old[:,:-1,1:3]-x
            dp[:,1:,0:2]=np.maximum(dp[:,1:,0:2],cand)
        ans=0
        for b in range(3): ans=max(ans,int(dp[b,:,b].max()))
        return ans
