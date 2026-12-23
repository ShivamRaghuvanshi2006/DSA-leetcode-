import numpy as np
from math import comb
class Solution:
    def hasSameDigits(self, s: str) -> bool:
        digits=np.array([ord(c)-48 for c in s],dtype=np.int64); n=len(s); m=n-2
        idx=np.arange(n,dtype=np.int64)
        odd=((idx & ~m)==0)
        first2=int(((odd[:m+1]*digits[:m+1]).sum())%2)
        second2=int(((odd[:m+1]*digits[1:]).sum())%2)
        if (first2-second2)%2!=0: return False
        Ctab=np.array([[comb(a,b)%5 if b<=a else 0 for b in range(5)] for a in range(5)],dtype=np.int64)
        coeff=np.ones(n,dtype=np.int64); pw=1
        while pw<=m:
            md=(m//pw)%5; idig=(idx//pw)%5; coeff=coeff*Ctab[md,idig]%5; pw*=5
        first5=int((coeff[:m+1]*digits[:m+1]).sum()%5)
        second5=int((coeff[:m+1]*digits[1:]).sum()%5)
        return (first5-second5)%5==0
