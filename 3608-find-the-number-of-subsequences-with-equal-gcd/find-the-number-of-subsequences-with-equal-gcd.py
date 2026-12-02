import math
from collections import defaultdict
class Solution:
    def subsequencePairCount(self, nums: list[int]) -> int:
        MOD=10**9+7
        dp={(0,0):1}
        for x in nums:
            items=list(dp.items())
            for (g1,g2),v in items:
                ng1 = x if g1==0 else math.gcd(g1,x)
                key=(ng1,g2)
                dp[key]=(dp.get(key,0)+v)%MOD
                ng2 = x if g2==0 else math.gcd(g2,x)
                key2=(g1,ng2)
                dp[key2]=(dp.get(key2,0)+v)%MOD
        ans=0
        for (g1,g2),v in dp.items():
            if g1!=0 and g1==g2:
                ans=(ans+v)%MOD
        return ans
