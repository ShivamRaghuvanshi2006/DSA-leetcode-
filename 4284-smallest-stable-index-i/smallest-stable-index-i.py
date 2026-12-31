class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        n=len(nums)
        suf=[0]*n; cur=nums[-1]
        for i in range(n-1,-1,-1):
            cur=min(cur,nums[i]); suf[i]=cur
        pref=-10**18
        for i in range(n):
            pref=max(pref,nums[i])
            if pref-suf[i]<=k: return i
        return -1
