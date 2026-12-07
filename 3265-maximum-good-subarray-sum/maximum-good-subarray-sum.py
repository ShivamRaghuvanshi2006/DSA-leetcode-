class Solution:
    def maximumSubarraySum(self, nums, k):
        from collections import defaultdict
        import math
        pref = 0
        best = {}  # value -> min pref before index
        ans = None
        for x in nums:
            for cand in (x - k, x + k):
                if cand in best:
                    s = pref + x - best[cand]
                    if ans is None or s > ans:
                        ans = s
            if x not in best or pref < best[x]:
                best[x] = pref
            pref += x
        return ans if ans is not None else 0