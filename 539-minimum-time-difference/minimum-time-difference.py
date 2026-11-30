class Solution:
    def findMinDifference(self, timePoints: list[str]) -> int:
        a=sorted(int(t[:2])*60+int(t[3:]) for t in timePoints)
        best=1440+a[0]-a[-1]
        for i in range(1,len(a)):
            best=min(best,a[i]-a[i-1])
            if best==0: return 0
        return best
