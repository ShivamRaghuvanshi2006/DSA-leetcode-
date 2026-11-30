class Solution:
    def subarraySum(self, nums, k: int) -> int:
        from collections import Counter
        c=Counter([0]); s=0; ans=0
        for v in nums:
            s+=v
            ans+=c[s-k]
            c[s]+=1
        return ans
