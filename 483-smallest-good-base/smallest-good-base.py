class Solution:
    def smallestGoodBase(self, n: str) -> str:
        N=int(n)
        def value(k,m):
            total=0; cur=1
            for _ in range(m):
                total+=cur
                if total>N: return total
                cur*=k
            return total
        maxm=N.bit_length()
        for m in range(maxm,1,-1):
            lo=2; hi=int(round(N**(1/(m-1))))+2 if m>2 else N-1
            hi=max(hi,2)
            while lo<=hi:
                mid=(lo+hi)//2; v=value(mid,m)
                if v==N: return str(mid)
                elif v<N: lo=mid+1
                else: hi=mid-1
        return str(N-1)