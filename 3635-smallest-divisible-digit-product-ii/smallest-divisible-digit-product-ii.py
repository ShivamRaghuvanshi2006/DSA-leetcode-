class Solution:
    def smallestNumber(self, num: str, t: int) -> str:
        need = [0,0,0,0]
        tt = t
        for idx,p in enumerate([2,3,5,7]):
            while tt % p == 0:
                tt //= p; need[idx] += 1
        if tt != 1:
            return "-1"
        A,B,C,D = need
        L = len(num)
        digits = [ord(ch)-48 for ch in num]
        EXP = [(0,0,0,0),(0,0,0,0),(1,0,0,0),(0,1,0,0),(2,0,0,0),(0,0,1,0),(1,1,0,0),(0,0,0,1),(3,0,0,0),(0,2,0,0)]
        opts = [(1,0),(0,1),(2,0),(1,1),(3,0),(0,2)]
        f = [[0]*(B+1) for _ in range(A+1)]
        for a in range(A+1):
            for b in range(B+1):
                if a==0 and b==0: continue
                best = 10**9
                for da,db in opts:
                    pa = a-da if a-da>0 else 0
                    pb = b-db if b-db>0 else 0
                    if pa==a and pb==b: continue
                    v = f[pa][pb]+1
                    if v < best: best = v
                f[a][b] = best
        def feasible(na,nb,nc,nd,rem):
            if na<0: na=0
            if nb<0: nb=0
            if nc<0: nc=0
            if nd<0: nd=0
            return nc+nd+f[na][nb] <= rem
        def build_suffix(suf_len, na,nb,nc,nd):
            out=[]
            for pos in range(suf_len):
                rem_after = suf_len-pos-1
                for d in range(1,10):
                    e=EXP[d]
                    na2 = na-e[0] if na>e[0] else 0
                    nb2 = nb-e[1] if nb>e[1] else 0
                    nc2 = nc-e[2] if nc>e[2] else 0
                    nd2 = nd-e[3] if nd>e[3] else 0
                    if feasible(na2,nb2,nc2,nd2,rem_after):
                        out.append(chr(48+d)); na,nb,nc,nd = na2,nb2,nc2,nd2; break
                else:
                    return None
            return ''.join(out)
        pref = [(0,0,0,0)]
        first_zero = L
        s2=s3=s5=s7=0
        for i,d in enumerate(digits):
            if d==0 and first_zero==L: first_zero=i
            e=EXP[d]; s2+=e[0]; s3+=e[1]; s5+=e[2]; s7+=e[3]
            pref.append((s2,s3,s5,s7))
        if first_zero==L and s2>=A and s3>=B and s5>=C and s7>=D:
            return num
        for p in range(min(L-1, first_zero), -1, -1):
            pa,pb,pc,pd = pref[p]
            start_d = digits[p]+1
            if start_d < 1: start_d = 1
            for d in range(start_d,10):
                e=EXP[d]
                na = A-pa-e[0]; nb = B-pb-e[1]; nc = C-pc-e[2]; nd = D-pd-e[3]
                if na<0: na=0
                if nb<0: nb=0
                if nc<0: nc=0
                if nd<0: nd=0
                rem = L-p-1
                if feasible(na,nb,nc,nd,rem):
                    suf = build_suffix(rem,na,nb,nc,nd)
                    if suf is not None:
                        return num[:p] + chr(48+d) + suf
        N = L+1
        while not feasible(A,B,C,D,N):
            N += 1
        suf = build_suffix(N,A,B,C,D)
        return suf if suf is not None else "-1"
