class Solution:
    def findRotateSteps(self, ring: str, key: str) -> int:
        from functools import lru_cache
        n = len(ring)
        from collections import defaultdict
        pos = defaultdict(list)
        for i, ch in enumerate(ring):
            pos[ch].append(i)
        @lru_cache(None)
        def dfs(i, j):
            if j == len(key):
                return 0
            best = float('inf')
            for k in pos[key[j]]:
                diff = abs(k - i)
                step = min(diff, n - diff) + 1 + dfs(k, j + 1)
                if step < best:
                    best = step
            return best
        return dfs(0, 0)
