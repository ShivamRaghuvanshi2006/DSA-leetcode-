class Solution:
    def longestSubsequence(self, nums: List[int]) -> int:
        if all(x==0 for x in nums):
            return 0
        x=0
        for v in nums:
            x^=v
        return len(nums) if x!=0 else len(nums)-1
