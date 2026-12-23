import heapq
class Solution:
    def getFinalState(self, nums: list[int], k: int, multiplier: int) -> list[int]:
        MOD=10**9+7; n=len(nums)
        if multiplier==1: return [x%MOD for x in nums]
        cnt=[0]*n; heap=[(x,i) for i,x in enumerate(nums)]; heapq.heapify(heap)
        mx=max(nums)
        while k>0 and heap[0][0]*multiplier<=mx:
            v,i=heapq.heappop(heap); cnt[i]+=1; v*=multiplier; heapq.heappush(heap,(v,i)); k-=1
        if k>0:
            order=sorted(heap)  # by (value,index)
            rounds,rem=divmod(k,n)
            for pos,(_,i) in enumerate(order):
                cnt[i]+=rounds+(1 if pos<rem else 0)
        return [nums[i]*pow(multiplier,cnt[i],MOD)%MOD for i in range(n)]
