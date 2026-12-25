class Solution:
    def minCost(self, n: int, edges: list[list[int]], k: int) -> int:
        if k>=n: return 0
        parent=list(range(n)); rank=[0]*n
        def find(x):
            while parent[x]!=x:
                parent[x]=parent[parent[x]]; x=parent[x]
            return x
        comps=n
        for u,v,w in sorted(edges,key=lambda e:e[2]):
            ru,rv=find(u),find(v)
            if ru!=rv:
                if rank[ru]<rank[rv]: ru,rv=rv,ru
                parent[rv]=ru
                if rank[ru]==rank[rv]: rank[ru]+=1
                comps-=1
                if comps<=k: return w
        return 0
