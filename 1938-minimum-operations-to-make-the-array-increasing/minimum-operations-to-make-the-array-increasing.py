class Solution:
    def minOperations(self, nums: list[int]) -> int:
        ans=0; prev=nums[0]
        for x in nums[1:]:
            if x<=prev: ans+=prev+1-x; x=prev+1
            prev=x
        return ans
