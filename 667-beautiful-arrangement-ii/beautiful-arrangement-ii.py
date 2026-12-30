class Solution:
    def constructArray(self, n: int, k: int) -> list[int]:
        res=[]; lo,hi=1,n
        # zigzag first k diffs using lo/hi extremes but need remain sequential after
        # Use numbers 1..k+1 for first segment, then k+2..n
        lo,hi=1,k+1
        for _ in range(k+1):
            if lo==hi:
                res.append(lo)
            elif len(res)%2==0:
                res.append(lo); lo+=1
            else:
                res.append(hi); hi-=1
        res.extend(range(k+2,n+1))
        return res
