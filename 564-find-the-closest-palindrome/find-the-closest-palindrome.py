class Solution:
    def nearestPalindromic(self, n: str) -> str:
        L=len(n); x=int(n)
        cands=set()
        cands.add(10**(L-1)-1)
        cands.add(10**L+1)
        pre=int(n[:(L+1)//2])
        for d in (-1,0,1):
            p=str(pre+d)
            if L%2==0:
                cand=p+p[::-1]
            else:
                cand=p+p[-2::-1]
            if cand and not (len(cand)>1 and cand[0]=='0'):
                cands.add(int(cand))
        cands.discard(x)
        best=min(cands, key=lambda v:(abs(v-x),v))
        return str(best)
