class Solution:
    def findMinHeightTrees(self, n, edges):
        if n==1:
            return [0]
        from collections import defaultdict,deque
        g=defaultdict(set)
        for u,v in edges:
            g[u].add(v);g[v].add(u)
        q=deque([i for i in range(n) if len(g[i])==1])
        rem=n
        while rem>2:
            rem-=len(q)
            for _ in range(len(q)):
                u=q.popleft()
                v=g[u].pop()
                g[v].remove(u)
                if len(g[v])==1:
                    q.append(v)
        return list(q)
