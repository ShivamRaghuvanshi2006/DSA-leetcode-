class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        from collections import defaultdict
        g=defaultdict(list)
        for a,b in tickets: g[a].append(b)
        for a in g: g[a].sort(reverse=True)
        res=[]; stack=['JFK']
        while stack:
            cur=stack[-1]
            if g[cur]: stack.append(g[cur].pop())
            else: res.append(stack.pop())
        return res[::-1]