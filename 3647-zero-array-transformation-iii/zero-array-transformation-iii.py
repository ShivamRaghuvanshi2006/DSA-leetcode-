class Solution:
    def maxRemoval(self, nums: List[int], queries: List[List[int]]) -> int:
        import heapq
        n=len(nums)
        at=[[] for _ in range(n)]
        for l,r in queries:
            if l<n: at[l].append(r)
        pool=[]  # max heap via negative
        selected_rs=[]  # min heap of r
        active=0; used=0
        for i in range(n):
            for r in at[i]:
                heapq.heappush(pool,-r)
            while selected_rs and selected_rs[0]<i:
                heapq.heappop(selected_rs); active-=1
            while active<nums[i]:
                if not pool:
                    return -1
                r=-heapq.heappop(pool)
                if r<i:
                    continue
                heapq.heappush(selected_rs,r); active+=1; used+=1
        return len(queries)-used
