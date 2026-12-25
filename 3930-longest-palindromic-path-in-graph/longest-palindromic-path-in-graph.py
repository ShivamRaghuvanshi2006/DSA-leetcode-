import numpy as np
class Solution:
    def maxLen(self, n: int, edges: list[list[int]], label: str) -> int:
        adj=[[] for _ in range(n)]
        for u,v in edges: adj[u].append(v); adj[v].append(u)
        size=1<<n; dp=np.zeros((size,n,n),dtype=bool); ans=1 if n else 0
        for i in range(n): dp[1<<i,i,i]=True
        for u,v in edges:
            if label[u]==label[v]:
                m=(1<<u)|(1<<v); dp[m,u,v]=True; dp[m,v,u]=True; ans=max(ans,2)
        masks_by_pop=[[] for _ in range(n+1)]
        for mask in range(size): masks_by_pop[bin(mask).count('1')].append(mask)
        masks_by_pop=[np.array(x,dtype=np.int64) for x in masks_by_pop]
        pairs=[(a,b) for a in range(n) for b in range(n) if a!=b and label[a]==label[b]]
        for layer in range(1,n-1):
            src_all=masks_by_pop[layer]
            if len(src_all)==0: continue
            for a,b in pairs:
                bits=(1<<a)|(1<<b); src=src_all[(src_all & bits)==0]
                if len(src)==0 or not adj[a] or not adj[b]: continue
                vals=dp[np.ix_(src,adj[a],adj[b])]
                reach=np.any(vals,axis=(1,2))
                if np.any(reach):
                    dst=src|bits; dp[dst,a,b]|=reach; ans=max(ans,layer+2)
        return ans
