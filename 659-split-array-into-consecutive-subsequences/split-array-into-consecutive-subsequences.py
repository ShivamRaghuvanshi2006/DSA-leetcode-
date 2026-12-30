import heapq
from collections import defaultdict
class Solution:
    def isPossible(self, nums: list[int]) -> bool:
        ends=defaultdict(list)
        for x in nums:
            if ends[x-1]:
                l=heapq.heappop(ends[x-1])
                ends[x].append(l+1) if False else heapq.heappush(ends[x],l+1)
            else:
                heapq.heappush(ends[x],1)
        return all(l>=3 for lst in ends.values() for l in lst)
