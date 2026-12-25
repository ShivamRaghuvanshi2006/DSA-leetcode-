class Solution:
    def processStr(self, s: str, k: int) -> str:
        INF=10**18; lens=[]; L=0
        for ch in s:
            if ch=='*': L=max(0,L-1)
            elif ch=='#': L=min(INF,L*2)
            elif ch=='%': pass
            else: L=min(INF,L+1)
            lens.append(L)
        if k>=L: return '.'
        for i in range(len(s)-1,-1,-1):
            ch=s[i]; prev=lens[i-1] if i>0 else 0
            if ch=='%': k=prev-1-k
            elif ch=='#':
                if prev and k>=prev: k-=prev
            elif ch=='*': pass
            else:
                if k==prev: return ch
        return '.'
