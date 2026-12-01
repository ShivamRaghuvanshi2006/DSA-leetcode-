class Solution:
    def countCompleteComponents(self, n, edges):
        g=[[] for _ in range(n)]
        for a,b in edges:
            g[a].append(b)
            g[b].append(a)
        vis=[False]*n
        ans=0
        from collections import deque
        for s in range(n):
            if vis[s]: continue
            q=deque([s]); vis[s]=True; comp=[]
            while q:
                u=q.popleft(); comp.append(u)
                for w in g[u]:
                    if not vis[w]:
                        vis[w]=True; q.append(w)
            k=len(comp)
            ec=sum(len(g[u]) for u in comp)//2
            if ec==k*(k-1)//2:
                ans+=1
        return ans
