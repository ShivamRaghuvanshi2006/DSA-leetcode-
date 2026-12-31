class Solution:
    def smallestNumber(self, num: str, t: int) -> str:
        req=[]
        tmp=t
        for p in (2,3,5,7):
            c=0
            while tmp%p==0:
                tmp//=p; c+=1
            req.append(c)
        if tmp!=1:
            return '-1'
        E2,E3,E5,E7=req
        EXP=[(0,0,0,0),(1,0,0,0),(0,1,0,0),(2,0,0,0),(0,0,1,0),(1,1,0,0),(0,0,0,1),(3,0,0,0),(0,2,0,0)]
        A=E2+3; B=E3+2
        INF=10**9
        exact=[[INF]*(B+1) for _ in range(A+1)]
        exact[0][0]=0
        moves=[(1,0),(0,1),(2,0),(1,1),(3,0),(0,2)]
        for a in range(A+1):
            for b in range(B+1):
                cur=exact[a][b]
                if cur>=INF: continue
                for da,db in moves:
                    na=a+da; nb=b+db
                    if na<=A and nb<=B and exact[na][nb]>cur+1:
                        exact[na][nb]=cur+1
        best=[[INF]*(B+2) for _ in range(A+2)]
        for a in range(A,-1,-1):
            for b in range(B,-1,-1):
                v=exact[a][b]
                if best[a+1][b]<v: v=best[a+1][b]
                if best[a][b+1]<v: v=best[a][b+1]
                best[a][b]=v
        def min_digits(r):
            a,b,c,d=r
            if a>E2: a=E2
            if b>E3: b=E3
            return c+d+best[a][b]
        def sub_req(r,exp):
            return (max(0,r[0]-exp[0]),max(0,r[1]-exp[1]),max(0,r[2]-exp[2]),max(0,r[3]-exp[3]))
        def is_zero(r):
            return r[0]==0 and r[1]==0 and r[2]==0 and r[3]==0
        def build_suffix(S,r):
            parts=[]
            while S>0 and not is_zero(r):
                md=min_digits(r)
                if S>md:
                    k=S-md
                    parts.append('1'*k); S-=k; continue
                chosen=None
                for dg in range(1,10):
                    r2=sub_req(r,EXP[dg-1])
                    if min_digits(r2)<=S-1:
                        chosen=dg; r=r2; break
                if chosen is None:
                    return None
                parts.append(str(chosen)); S-=1
            if S>0:
                parts.append('1'*S)
            return ''.join(parts)
        n=len(num)
        digits=[ord(ch)-48 for ch in num]
        pref=[(0,0,0,0)]*(n+1)
        prefz=[0]*(n+1)
        cur=(0,0,0,0); z=0
        for i,dg in enumerate(digits):
            if dg==0:
                z+=1
            else:
                e=EXP[dg-1]
                cur=(min(E2,cur[0]+e[0]),min(E3,cur[1]+e[1]),min(E5,cur[2]+e[2]),min(E7,cur[3]+e[3]))
            pref[i+1]=cur; prefz[i+1]=z
        if prefz[n]==0 and is_zero(sub_req(tuple(req),pref[n])):
            return num
        for i in range(n-1,-1,-1):
            if prefz[i]>0:
                continue
            S=n-i-1
            base=pref[i]
            start=max(digits[i]+1,1)
            for dg in range(start,10):
                r0=sub_req(tuple(req),base)
                r=sub_req(r0,EXP[dg-1])
                if min_digits(r)<=S:
                    suf=build_suffix(S,r)
                    if suf is not None:
                        return num[:i]+str(dg)+suf
        L0=max(n+1,min_digits(tuple(req)))
        suf=build_suffix(L0,tuple(req))
        return suf if suf is not None else '-1'
