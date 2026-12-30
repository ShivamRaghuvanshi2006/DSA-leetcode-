import heapq
class Solution:
    def smallestRange(self, nums: list[list[int]]) -> list[int]:
        heap=[(lst[0],i,0) for i,lst in enumerate(nums)]
        heapq.heapify(heap)
        cur_max=max(x[0] for x in heap)
        best=[nums[0][0],10**18]
        while heap:
            mn,i,p=heapq.heappop(heap)
            if cur_max-mn < best[1]-best[0] or (cur_max-mn==best[1]-best[0] and mn<best[0]):
                best=[mn,cur_max]
            if p+1>=len(nums[i]): break
            nxt=nums[i][p+1]
            cur_max=max(cur_max,nxt)
            heapq.heappush(heap,(nxt,i,p+1))
        return best
