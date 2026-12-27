class Solution:
    def countNumbersWithUniqueDigits(self, n: int) -> int:
        if n==0: return 1
        ans=10; term=9
        for k in range(2,n+1):
            term*=10-k+1 if False else (11-k)
            ans+=term*(9 if k==2 else 1) if k==2 else 0
        # recompute cleanly
        ans=10; f=9
        for k in range(2,n+1):
            f*=11-k
            ans+=f
        return ans