class Solution:
    def maxDistance(self, arrays: list[list[int]]) -> int:
        import heapq
        mins=[]; maxs=[]
        for i,a in enumerate(arrays):
            heapq.heappush(mins,(a[0],i)); heapq.heappush(maxs,(-a[-1],i))
        lo,i=heapq.heappop(mins); hi,j=heapq.heappop(maxs)
        if i!=j: return -hi-lo
        return max(-hi-mins[0][0], maxs[0][0]*-1-lo) if False else max(abs(-hi-mins[0][0]), abs(-maxs[0][0]-lo))
