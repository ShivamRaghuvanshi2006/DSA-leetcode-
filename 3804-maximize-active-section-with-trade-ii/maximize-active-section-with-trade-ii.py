class Solution:
    def maxActiveSectionsAfterTrade(self, s: str, queries: list[list[int]]) -> list[int]:
        n=len(s)
        total_all=s.count('1')
        runs=[]
        i=0
        while i<n:
            j=i
            while j<n and s[j]==s[i]:
                j+=1
            runs.append([s[i],i,j-1])
            i=j
        m=len(runs)
        starts=[r[1] for r in runs]
        lens=[r[2]-r[1]+1 for r in runs]
        NEG=-10**9
        gain=[NEG]*m
        for k in range(m):
            if runs[k][0]=='1' and k-1>=0 and k+1<m and runs[k-1][0]=='0' and runs[k+1][0]=='0':
                gain[k]=lens[k-1]+lens[k+1]
        LOG=(m+1).bit_length()
        st=[gain[:]]
        for b in range(1,LOG):
            prev=st[-1]
            sz=m-(1<<b)+1
            if sz<=0:
                st.append([]); continue
            cur=[NEG]*sz
            half=1<<(b-1)
            for idx in range(sz):
                a=prev[idx]; bb=prev[idx+half]
                cur[idx]=a if a>bb else bb
            st.append(cur)
        def run_idx(pos):
            import bisect
            return bisect.bisect_right(starts,pos)-1
        def range_max(L,R):
            if L>R: return NEG
            b=(R-L+1).bit_length()-1
            a=st[b][L]; bb=st[b][R-(1<<b)+1]
            return a if a>bb else bb
        ans=[]
        for l,r in queries:
            rl=run_idx(l); rr=run_idx(r)
            if rl==rr:
                ans.append(total_all)
                continue
            best=NEG
            midL=rl+2; midR=rr-2
            if midL<=midR:
                best=range_max(midL,midR)
            cands={rl+1,rr-1}
            for idx in cands:
                if idx<=rl or idx>=rr: continue
                if runs[idx][0]!='1': continue
                if runs[idx-1][0]!='0' or runs[idx+1][0]!='0': continue
                ls=max(runs[idx-1][1],l); le=min(runs[idx-1][2],r)
                left_len=le-ls+1 if le>=ls else 0
                rs=max(runs[idx+1][1],l); re=min(runs[idx+1][2],r)
                right_len=re-rs+1 if re>=rs else 0
                if left_len>0 and right_len>0:
                    if left_len+right_len>best: best=left_len+right_len
            if best<0: best=0
            ans.append(total_all+best)
        return ans
