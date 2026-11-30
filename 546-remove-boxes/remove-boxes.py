class Solution:
    def removeBoxes(self, boxes) -> int:
        from functools import lru_cache
        n=len(boxes)
        @lru_cache(None)
        def dp(l,r,k):
            if l>r: return 0
            # merge same at l
            while l+1<=r and boxes[l+1]==boxes[l]:
                l+=1; k+=1
            best=(k+1)*(k+1)+dp(l+1,r,0)
            for m in range(l+1,r+1):
                if boxes[m]==boxes[l]:
                    best=max(best, dp(l+1,m-1,0)+dp(m,r,k+1))
            return best
        return dp(0,n-1,0)
