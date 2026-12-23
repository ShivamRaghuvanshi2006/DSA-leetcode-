class Solution:
    def numberOfArithmeticSlices(self, nums: list[int]) -> int:
        dp=[{} for _ in nums]; total=0
        for i in range(len(nums)):
            for j in range(i):
                d=nums[i]-nums[j]
                cnt=dp[j].get(d,0)
                total+=cnt
                dp[i][d]=dp[i].get(d,0)+cnt+1
        return total
