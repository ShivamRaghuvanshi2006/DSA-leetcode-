class Solution:
    def pathExistenceQueries(self, n, nums, maxDiff, queries):
        import bisect
        order = sorted(range(n), key=lambda i: nums[i])
        vals = [nums[i] for i in order]
        inv = [0]*n
        for idx, o in enumerate(order):
            inv[o]=idx
        nxt=[0]*n
        r=0
        for l in range(n):
            if r<l: r=l
            while r+1<n and vals[r+1]-vals[l]<=maxDiff:
                r+=1
            nxt[l]=r
        LOG=(n).bit_length()
        up=[nxt[:]]
        for k in range(1,LOG):
            prev=up[-1]
            cur=[0]*n
            for i in range(n):
                cur[i]=prev[prev[i]]
            up.append(cur)
        # components for quick -1
        comp=[0]*n
        c=0
        for i in range(1,n):
            if vals[i]-vals[i-1]>maxDiff:
                c+=1
            comp[i]=c
        # map comp to original? use sorted pos
        res=[]
        for u,v in queries:
            if u==v:
                res.append(0)
                continue
            pu=inv[u]; pv=inv[v]
            if comp[pu]!=comp[pv]:
                res.append(-1)
                continue
            L=pv if pu>pv else pu
            R=pv if pu<pv else pu
            # need L<R
            if nxt[L]>=R:
                res.append(1)
                continue
            cur=L
            ans=0
            for k in range(LOG-1,-1,-1):
                nk=up[k][cur]
                if nk<R and nk!=cur:
                    cur=nk
                    ans+=1<<k
            # one final jump
            ans+=1
            # verify: after ans jumps we reach? greedy ensures
            res.append(ans+ (0 if nxt[cur]>=R else 0))
            # Actually if still not reachable (shouldn't happen), mark -1
            # nxt[cur] must be >=R now because same component
            if nxt[cur]<R:
                res[-1]=-1
        return res
