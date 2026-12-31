class Solution:
    def remainingMethods(self, n: int, k: int, invocations: List[List[int]]) -> List[int]:
        adj=[[] for _ in range(n)]
        for a,b in invocations:
            adj[a].append(b)
        susp=[False]*n
        stack=[k]; susp[k]=True
        while stack:
            u=stack.pop()
            for v in adj[u]:
                if not susp[v]:
                    susp[v]=True; stack.append(v)
        for a,b in invocations:
            if susp[b] and not susp[a]:
                return list(range(n))
        return [i for i in range(n) if not susp[i]]
