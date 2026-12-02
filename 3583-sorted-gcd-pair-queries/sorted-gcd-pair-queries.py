import math, bisect
class Solution:
    def gcdValues(self, nums: list[int], queries: list[int]) -> list[int]:
        mx=max(nums)
        freq=[0]*(mx+1)
        for v in nums:
            freq[v]+=1
        cnt=[0]*(mx+1)
        for d in range(1,mx+1):
            s=0
            for m in range(d,mx+1,d):
                s+=freq[m]
            cnt[d]=s*(s-1)//2
        exact=[0]*(mx+2)
        for d in range(mx,0,-1):
            s=cnt[d]
            for m in range(2*d,mx+1,d):
                s-=exact[m]
            exact[d]=s
        pref=[0]*(mx+1)
        run=0
        for d in range(1,mx+1):
            run+=exact[d]
            pref[d]=run
        # pref[0]=0
        ans=[]
        for q in queries:
            # find smallest g with pref[g]>q
            lo,hi=1,mx
            while lo<hi:
                mid=(lo+hi)//2
                if pref[mid]>q:
                    hi=mid
                else:
                    lo=mid+1
            ans.append(lo)
        return ans
