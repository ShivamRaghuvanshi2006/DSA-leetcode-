import heapq, bisect
class Solution:
    def earliestSecondToMarkIndices(self, nums, changeIndices):
        n=len(nums)
        m=len(changeIndices)
        indexToFirst={}
        for s, idx1 in enumerate(changeIndices):
            idx=idx1-1
            if nums[idx]>0 and idx not in indexToFirst:
                indexToFirst[idx]=s
        secondToIndex={s:i for i,s in indexToFirst.items()}
        numsSum=sum(nums)
        def canMark(maxSecond):
            import heapq
            heap=[]
            marks=0
            for second in range(maxSecond-1,-1,-1):
                if second in secondToIndex:
                    index=secondToIndex[second]
                    heapq.heappush(heap, nums[index])
                    if marks==0:
                        heapq.heappop(heap)
                        marks+=1
                    else:
                        marks-=1
                else:
                    marks+=1
            heapSize=len(heap)
            decMark=(numsSum-sum(heap))+(n-heapSize)
            zeroMark=heapSize+heapSize
            return decMark+zeroMark<=maxSecond
        lo,hi=0,m+1
        # binary search smallest true
        while lo<hi:
            mid=(lo+hi)//2
            if canMark(mid):
                hi=mid
            else:
                lo=mid+1
        return lo if lo<=m else -1