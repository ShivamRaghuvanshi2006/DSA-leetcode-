class Solution:
    def remainingMethods(self, n: int, k: int, invocations: List[List[int]]) -> List[int]:
        adj=[[] for _ in range(n)]
        for a,b in invocations: adj[a].append(b)
        susp=set([k]); stack=[k]
        while stack:
            u=stack.pop()
            for v in adj[u]:
                if v not in susp:
                    susp.add(v); stack.append(v)
        for a,b in invocations:
            if a not in susp and b in susp:
                return list(range(n))
        return [i for i in range(n) if i not in susp]
