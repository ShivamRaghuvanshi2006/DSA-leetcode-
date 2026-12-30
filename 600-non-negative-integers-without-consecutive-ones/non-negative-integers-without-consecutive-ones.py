class Solution:
    def findIntegers(self, n: int) -> int:
        s=bin(n)[2:]
        L=len(s)
        fib=[0]*(L+2)
        fib[1]=1; fib[2]=2
        for i in range(3,L+2): fib[i]=fib[i-1]+fib[i-2] if i>2 else 2
        # fib[k] = count of length-k strings without consecutive ones (leading zeros allowed)
        # compute properly
        a,b=1,2
        fibs=[0,b]  # placeholder
        # simple DP counting length counting numbers with <2^k etc: use recursion
        from functools import lru_cache
        @lru_cache(None)
        def count(pos, prev_one, tight):
            if pos==L: return 1
            limit=int(s[pos]) if tight else 1
            total=0
            for dig in range(limit+1):
                if prev_one and dig==1: continue
                total+=count(pos+1, dig==1, tight and dig==limit)
            return total
        return count(0,False,True)
