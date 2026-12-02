class Solution:
    def pathExistenceQueries(self, n: int, nums: list[int], maxDiff: int, queries: list[list[int]]) -> list[int]:
        order = sorted(range(n), key=lambda x: nums[x])
        a = [nums[i] for i in order]
        pos = [0]*n
        for idx, node in enumerate(order):
            pos[node] = idx
        R = [0]*n
        r = 0
        for i in range(n):
            if r < i:
                r = i
            while r+1 < n and a[r+1]-a[i] <= maxDiff:
                r += 1
            R[i] = r
        LOG = 18
        up = [R[:]]
        for k in range(1, LOG):
            prev = up[k-1]
            cur = [0]*n
            for i in range(n):
                cur[i] = prev[prev[i]]
            up.append(cur)
        res = []
        for u,v in queries:
            if u == v:
                res.append(0)
                continue
            pu, pv = pos[u], pos[v]
            if pu > pv:
                pu, pv = pv, pu
            # check same component: if any gap > maxDiff between pu..pv
            # quick check via binary lifting reachability: if max reach from pu < pv and component split, but use loop to detect
            # Since R monotonic and components contiguous, we can check if lifting max reaches pv
            if up[LOG-1][pu] < pv and R[up[LOG-1][pu]] < pv:
                # need to verify truly unreachable: max reachable from pu is up[LOG-1][pu] closure
                # if still < pv then disconnected
                # Actually up max may still be < pv but connected requires more than 2^LOG jumps (impossible since n<2^17)
                res.append(-1)
                continue
            if R[pu] >= pv:
                res.append(1)
                continue
            cur = pu
            ans = 0
            for k in range(LOG-1, -1, -1):
                nxt = up[k][cur]
                if nxt < pv and nxt != cur:
                    ans += (1 << k)
                    cur = nxt
            # one more jump
            ans += 1
            # after ans jumps, check if reaches (should, else need one more if not monotonic? but our loop ensures R[cur]>=pv? if not, need extra)
            # In case R[cur] < pv, need one more
            if R[cur] < pv:
                # need one more jump (cur advanced to R[cur])
                # Actually our ans counted final jump? Let's adjust: we haven't moved final yet
                # We did ans+=1 for final jump, so if R[cur]>=pv done else need +1 more
                # Check second jump
                cur = R[cur]
                ans += 1
                if cur < pv and R[cur] < pv:
                    # still not reachable -> disconnected (shouldn't happen)
                    res.append(-1)
                    continue
            res.append(ans)
        return res
