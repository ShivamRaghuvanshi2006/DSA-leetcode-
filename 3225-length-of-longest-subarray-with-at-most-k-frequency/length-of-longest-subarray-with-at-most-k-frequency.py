class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:
        from collections import Counter
        cnt=Counter()
        left=0; best=0
        for right,x in enumerate(nums):
            cnt[x]+=1
            while cnt[x]>k:
                cnt[nums[left]]-=1; left+=1
            best=max(best,right-left+1)
        return best
