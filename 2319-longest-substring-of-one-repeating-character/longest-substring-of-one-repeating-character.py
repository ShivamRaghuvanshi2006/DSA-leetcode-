class Solution:
    def longestRepeating(self, s: str, queryCharacters: str, queryIndices: list[int]) -> list[int]:
        n=len(s)
        size=1
        while size<n: size*=2
        tot=2*size
        Lc=['']*tot; Rc=['']*tot; P=[0]*tot; S=[0]*tot; B=[0]*tot; Ln=[0]*tot
        for i in range(size):
            node=size+i; Ln[node]=1; P[node]=S[node]=B[node]=1
            ch=s[i] if i<n else chr(1000+i)
            Lc[node]=ch; Rc[node]=ch
        def merge(dst,a,b):
            Lc[dst]=Lc[a]; Rc[dst]=Rc[b]; Ln[dst]=Ln[a]+Ln[b]
            P[dst]=P[a]+(P[b] if P[a]==Ln[a] and Rc[a]==Lc[b] else 0)
            S[dst]=S[b]+(S[a] if S[b]==Ln[b] and Rc[a]==Lc[b] else 0)
            best=B[a] if B[a]>=B[b] else B[b]
            if Rc[a]==Lc[b]:
                cand=S[a]+P[b]
                if cand>best: best=cand
            B[dst]=best
        for node in range(size-1,0,-1):
            merge(node,node*2,node*2+1)
        arr=list(s)
        ans=[]
        for qc,qi in zip(queryCharacters,queryIndices):
            arr[qi]=qc
            node=size+qi; Lc[node]=qc; Rc[node]=qc
            node//=2
            while node:
                merge(node,node*2,node*2+1)
                node//=2
            ans.append(B[1])
        return ans
