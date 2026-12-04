class Solution:
    def minimumSumSubarray(self, nums, l, r):
        n=len(nums)
        pre=[0]*(n+1)
        for i,x in enumerate(nums):
            pre[i+1]=pre[i]+x
        ans=float('inf')
        for ln in range(l,r+1):
            for i in range(n-ln+1):
                s=pre[i+ln]-pre[i]
                if s>0:
                    ans=min(ans,s)
        return ans if ans!=float('inf') else -1
