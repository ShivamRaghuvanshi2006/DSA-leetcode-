class Solution:
    def findPairs(self, nums, k: int) -> int:
        from collections import Counter
        c=Counter(nums)
        if k==0:
            return sum(1 for v in c.values() if v>1)
        s=set(nums)
        return sum(1 for x in s if x+k in s)
