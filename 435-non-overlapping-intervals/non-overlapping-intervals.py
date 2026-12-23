class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x:x[1]); cnt=0; prev=-10**18
        for s,e in intervals:
            if s<prev: cnt+=1
            else: prev=e
        return cnt
