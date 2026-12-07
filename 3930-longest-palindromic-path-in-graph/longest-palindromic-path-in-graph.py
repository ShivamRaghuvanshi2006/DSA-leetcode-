class Solution:
    def maxLen(self, n, edges, label):
        adj=[[] for _ in range(n)]
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        lab=[ord(c)-97 for c in label]
        from collections import deque
        vis=set()
        q=deque()
        for u in range(n):
            m=1<<u
            vis.add((m<<8)|(u<<4)|u)
            q.append((m,u,u))
        best=1
        if n==1:
            return 1
        for u,v in edges:
            if lab[u]==lab[v]:
                m=(1<<u)|(1<<v)
                a,b=(u,v) if u<v else (v,u)
                code=(m<<8)|(a<<4)|b
                if code not in vis:
                    vis.add(code)
                    q.append((m,a,b))
                    best=2
        # BFS
        while q:
            mask,u,v=q.popleft()
            # popcount prune
            # expand
            if u==v:
                # need two distinct neighbors
                nbrs=[w for w in adj[u] if not (mask>>w & 1)]
                L=len(nbrs)
                for i in range(L):
                    u2=nbrs[i]
                    lu=lab[u2]
                    for j in range(i+1,L):
                        v2=nbrs[j]
                        if lu!=lab[v2]:
                            continue
                        m2=mask|(1<<u2)|(1<<v2)
                        a,b=(u2,v2) if u2<v2 else (v2,u2)
                        code=(m2<<8)|(a<<4)|b
                        if code in vis:
                            continue
                        vis.add(code)
                        bc=m2.bit_count()
                        if bc>best:
                            best=bc
                            if best==n or (best==n-1 and n%2==1):
                                # can't do better if parity allows? max could still be n
                                if best==n:
                                    return n
                        q.append((m2,a,b))
            else:
                for u2 in adj[u]:
                    if mask>>u2 & 1:
                        continue
                    lu=lab[u2]
                    for v2 in adj[v]:
                        if v2==u2:
                            continue
                        if mask>>v2 & 1:
                            continue
                        if lu!=lab[v2]:
                            continue
                        m2=mask|(1<<u2)|(1<<v2)
                        a,b=(u2,v2) if u2<v2 else (v2,u2)
                        code=(m2<<8)|(a<<4)|b
                        if code in vis:
                            continue
                        vis.add(code)
                        bc=m2.bit_count()
                        if bc>best:
                            best=bc
                            if best>=n-1:
                                if best==n:
                                    return n
                                # if n even and best==n-1 impossible (even palindrome? odd length possible) keep going
                        q.append((m2,a,b))
        return best