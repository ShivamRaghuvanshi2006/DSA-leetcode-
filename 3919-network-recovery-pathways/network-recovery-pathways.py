from collections import deque
class Solution:
    def findMaxPathScore(self, edges: list[list[int]], online: list[bool], k: int) -> int:
        n=len(online); adj=[[] for _ in range(n)]; indeg=[0]*n
        for u,v,c in edges: adj[u].append((v,c)); indeg[v]+=1
        q=deque([i for i in range(n) if indeg[i]==0]); topo=[]
        while q:
            u=q.popleft(); topo.append(u)
            for v,c in adj[u]:
                indeg[v]-=1
                if indeg[v]==0: q.append(v)
        INF=10**30
        def feasible(mid):
            dist=[INF]*n; dist[0]=0
            for u in topo:
                du=dist[u]
                if du==INF or not online[u]: continue
                for v,c in adj[u]:
                    if c<mid or not online[v]: continue
                    nd=du+c
                    if nd<=k and nd<dist[v]: dist[v]=nd
            return dist[n-1]<=k
        vals=sorted({c for _,_,c in edges})
        if not vals or not feasible(0): return -1
        lo,hi=0,len(vals)-1; ans=vals[0]
        while lo<=hi:
            mid=(lo+hi)//2
            if feasible(vals[mid]): ans=vals[mid]; lo=mid+1
            else: hi=mid-1
        return ans
