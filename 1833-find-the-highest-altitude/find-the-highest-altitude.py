class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        cur=best=0
        for g in gain: cur+=g; best=max(best,cur)
        return best
