class Solution:
    def minimumDeletions(self, nums: list[int]) -> int:
        n=len(nums)
        mn=nums.index(min(nums)); mx=nums.index(max(nums))
        if mn==mx: return 1
        lo,hi=min(mn,mx),max(mn,mx)
        return min(hi+1, n-lo, (lo+1)+(n-hi))
