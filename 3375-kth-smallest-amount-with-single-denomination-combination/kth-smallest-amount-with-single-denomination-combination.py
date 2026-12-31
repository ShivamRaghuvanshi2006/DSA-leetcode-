class Solution:
    def findKthSmallest(self, coins: List[int], k: int) -> int:
        from math import gcd
        hi=min(coins)*k
        mp={}
        m=len(coins)
        for mask in range(1,1<<m):
            l=1; bits=0
            for i in range(m):
                if mask>>i & 1:
                    bits+=1
                    l=l*coins[i]//gcd(l,coins[i])
                    if l>hi:
                        break
            if l>hi:
                continue
            sign=1 if bits%2==1 else -1
            mp[l]=mp.get(l,0)+sign
        terms=[(l,s) for l,s in mp.items() if s]
        def cnt(x):
            total=0
            for l,s in terms:
                total+=s*(x//l)
            return total
        lo=1
        while lo<hi:
            mid=(lo+hi)//2
            if cnt(mid)>=k:
                hi=mid
            else:
                lo=mid+1
        return lo
