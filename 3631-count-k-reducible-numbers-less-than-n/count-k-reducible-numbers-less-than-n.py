class Solution:
    def countKReducibleNumbers(self, s: str, k: int) -> int:
        MOD=10**9+7
        L=len(s)
        def steps(y):
            c=0
            while y!=1:
                y=bin(y).count('1'); c+=1
            return c
        allowed=[c for c in range(1,L+1) if steps(c)<=k-1]
        from math import comb
        ans=0; ones=0
        for i,ch in enumerate(s):
            if ch=='1':
                rem=L-i-1
                for c in allowed:
                    need=c-ones
                    if 0<=need<=rem:
                        ans=(ans+comb(rem,need))%MOD
                ones+=1
        return ans
