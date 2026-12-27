class Solution:
    def fourSumCount(self, nums1: list[int], nums2: list[int], nums3: list[int], nums4: list[int]) -> int:
        from collections import Counter
        c=Counter(a+b for a in nums1 for b in nums2); ans=0
        for a in nums3:
            for b in nums4: ans+=c.get(-a-b,0)
        return ans