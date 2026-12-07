class Solution:
    def supersequences(self, words):
        uniq = sorted({ch for w in words for ch in w})
        k = len(uniq)
        idx = {ch:i for i,ch in enumerate(uniq)}
        M = set()
        edges = []
        for w in words:
            a,b = w[0], w[1]
            if a == b:
                M.add(idx[a])
            else:
                edges.append((idx[a], idx[b]))
        # dedupe edges
        edges = list(set(edges))
        adj=[[] for _ in range(k)]
        for a,b in edges:
            adj[a].append(b)
        def acyclic(keep):
            # keep: set/list of nodes in R; check induced subgraph acyclic
            keep_set = set(keep)
            indeg={u:0 for u in keep}
            for a,b in edges:
                if a in keep_set and b in keep_set:
                    indeg[b]+=1
            from collections import deque
            q=deque([u for u in keep if indeg[u]==0])
            cnt=0
            while q:
                u=q.popleft()
                cnt+=1
                for v in adj[u]:
                    if v in keep_set:
                        indeg[v]-=1
                        if indeg[v]==0:
                            q.append(v)
            return cnt==len(keep)
        must = set(M)
        best = None
        res_sets=[]
        # iterate over all D superset of must
        # represent D as bitmask
        for mask in range(1<<k):
            ok=True
            for m in must:
                if not (mask>>m & 1):
                    ok=False
                    break
            if not ok:
                continue
            R=[i for i in range(k) if not (mask>>i & 1)]
            if not acyclic(R):
                continue
            sz=bin(mask).count('1')
            if best is None or sz<best:
                best=sz
                res_sets=[mask]
            elif sz==best:
                res_sets.append(mask)
        out=[]
        for mask in res_sets:
            freq=[0]*26
            for i,ch in enumerate(uniq):
                freq[ord(ch)-97]= 2 if (mask>>i & 1) else 1
            out.append(freq)
        return out