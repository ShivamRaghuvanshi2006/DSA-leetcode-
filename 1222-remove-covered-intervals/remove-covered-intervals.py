class Solution:
    def removeCoveredIntervals(self, intervals):
        intervals.sort(key=lambda x:(x[0],-x[1]))
        cnt=0
        maxR=-1
        for l,r in intervals:
            if r>maxR:
                cnt+=1
                maxR=r
        return cnt
