class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        from collections import deque
        bankset=set(bank)
        if endGene not in bankset: return -1
        q=deque([(startGene,0)]); seen={startGene}
        while q:
            cur,d=q.popleft()
            if cur==endGene: return d
            for i,ch in enumerate(cur):
                for c in "ACGT":
                    nxt=cur[:i]+c+cur[i+1:]
                    if nxt in bankset and nxt not in seen:
                        seen.add(nxt); q.append((nxt,d+1))
        return -1
