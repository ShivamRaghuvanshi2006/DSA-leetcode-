class Solution:
    def findRadius(self, houses: list[int], heaters: list[int]) -> int:
        import bisect
        heaters.sort(); ans=0
        for h in houses:
            i=bisect.bisect_left(heaters,h); d=10**18
            if i<len(heaters): d=min(d,abs(heaters[i]-h))
            if i>0: d=min(d,abs(heaters[i-1]-h))
            ans=max(ans,d)
        return ans