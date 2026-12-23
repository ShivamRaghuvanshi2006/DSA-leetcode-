class Solution:
    def stoneGameVIII(self, stones):
        n = len(stones)
        if n == 1:
            return 0
        pre = [0] * n
        run = 0
        for i, v in enumerate(stones):
            run += v
            pre[i] = run
        best = pre[n - 1]
        for i in range(n - 2, 0, -1):
            cand = pre[i] - best
            if cand > best:
                best = cand
        return best