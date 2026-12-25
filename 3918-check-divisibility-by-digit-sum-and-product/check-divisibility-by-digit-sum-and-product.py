class Solution:
    def checkDivisibility(self, n: int) -> bool:
        s=str(n); ds=sum(int(c) for c in s); prod=1
        for c in s: prod*=int(c)
        return n%(ds+prod)==0
