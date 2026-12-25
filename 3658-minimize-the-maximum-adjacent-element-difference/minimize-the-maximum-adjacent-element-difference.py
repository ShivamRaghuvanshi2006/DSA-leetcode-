class Solution:
    def minDifference(self, nums: List[int]) -> int:
        n=len(nums)
        D0=0
        for i in range(n-1):
            if nums[i]!=-1 and nums[i+1]!=-1:
                D0=max(D0, abs(nums[i]-nums[i+1]))
        fixed=[i for i,v in enumerate(nums) if v!=-1]
        if not fixed:
            return 0
        gaps=[]
        if fixed[0]>0:
            gaps.append((None, nums[fixed[0]], fixed[0]))
        for idx in range(len(fixed)-1):
            a=fixed[idx]; b=fixed[idx+1]
            if b>a+1:
                gaps.append((nums[a], nums[b], b-a-1))
        if fixed[-1]<n-1:
            gaps.append((nums[fixed[-1]], None, n-1-fixed[-1]))
        internal=[g for g in gaps if g[0] is not None and g[1] is not None]
        if not internal:
            return D0
        INF=10**18
        def intersect_intervals(cur, allowed):
            out=[]
            for l,r in cur:
                for al,ar in allowed:
                    nl=max(l,al); nr=min(r,ar)
                    if nl<=nr: out.append((nl,nr))
            out.sort()
            merged=[]
            for l,r in out:
                if merged and l<=merged[-1][1]+1:
                    if r>merged[-1][1]: merged[-1]=(merged[-1][0],r)
                else:
                    merged.append((l,r))
            return merged
        def exists_y(x,D):
            cur=[(1,INF)]
            for A,B,g in gaps:
                if A is None:
                    F=B
                    if abs(x-F)<=D: continue
                    cur=intersect_intervals(cur,[(F-D,F+D)])
                elif B is None:
                    F=A
                    if abs(x-F)<=D: continue
                    cur=intersect_intervals(cur,[(F-D,F+D)])
                else:
                    lo=max(A,B)-D; hi=min(A,B)+D
                    if lo<=hi and lo<=x<=hi: continue
                    allowed=[]
                    if lo<=hi: allowed.append((lo,hi))
                    if g>=2:
                        xA=abs(x-A)<=D; xB=abs(x-B)<=D
                        if xA and not xB:
                            allowed.append((max(B-D,x-D), min(B+D,x+D)))
                        elif xB and not xA:
                            allowed.append((max(A-D,x-D), min(A+D,x+D)))
                    allowed=[(l,r) for l,r in allowed if l<=r]
                    if not allowed: return False
                    cur=intersect_intervals(cur,allowed)
                if not cur: return False
            return bool(cur)
        def check(D):
            if D<D0: return False
            candx=set()
            def lb(g):
                A,B,gg=g; dist=abs(A-B)
                return (dist+1)//2 if gg==1 else (dist+2)//3
            anchors=[internal[0], internal[-1], max(internal, key=lb)]
            for A0,B0,g0 in anchors:
                for base in (A0,B0):
                    for delta in (-D,0,D):
                        if base+delta>=1: candx.add(base+delta)
                lo=max(A0,B0)-D; hi=min(A0,B0)+D
                if lo<=hi:
                    candx.add(max(1,lo)); candx.add(hi)
            for x in candx:
                if exists_y(x,D): return True
            return False
        lo,hi=D0,10**9
        while lo<hi:
            mid=(lo+hi)//2
            if check(mid): hi=mid
            else: lo=mid+1
        return lo
