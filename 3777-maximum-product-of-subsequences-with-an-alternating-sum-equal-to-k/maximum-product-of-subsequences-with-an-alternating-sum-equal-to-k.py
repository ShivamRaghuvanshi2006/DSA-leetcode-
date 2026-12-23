class Solution:
    def maxProduct(self, nums: list[int], k: int, limit: int) -> int:
        INF=limit+1; dp=[dict(),dict()]
        for x in nums:
            additions=[]; additions.append((1,x,x if x<=limit else INF))
            for p in (0,1):
                sign=1 if p==0 else -1; np=1-p
                for s,prods in list(dp[p].items()):
                    ns=s+sign*x
                    for prod in prods:
                        if x==0: nprod=0
                        elif prod==INF or prod*x>limit: nprod=INF
                        else: nprod=prod*x
                        additions.append((np,ns,nprod))
            for np,ns,nprod in additions: dp[np].setdefault(ns,set()).add(nprod)
        ans=-1
        for p in (0,1):
            for prod in dp[p].get(k,()):
                if prod<=limit: ans=max(ans,prod)
        return ans
