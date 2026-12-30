class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        total=sum(nums)
        if (total+target)%2!=0 or total<abs(target):
            return 0
        need=(total+target)//2
        dp=[0]*(need+1)
        dp[0]=1
        for x in nums:
            for s in range(need, x-1, -1):
                dp[s]+=dp[s-x]
        return dp[need]
