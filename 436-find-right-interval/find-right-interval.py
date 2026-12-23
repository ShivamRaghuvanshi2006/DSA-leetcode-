class Solution:
    def findRightInterval(self, intervals: list[list[int]]) -> list[int]:
        import bisect
        starts=sorted((s,i) for i,(s,e) in enumerate(intervals))
        keys=[s for s,_ in starts]; res=[]
        for s,e in intervals:
            j=bisect.bisect_left(keys,e)
            res.append(starts[j][1] if j<len(starts) else -1)
        return res
