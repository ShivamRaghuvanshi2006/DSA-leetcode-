class Solution:
    def combinationSum4(self, nums: list[int], target: int) -> int:
        dp=[0]*(target+1); dp[0]=1
        for s in range(1,target+1):
            for x in nums:
                if s>=x: dp[s]+=dp[s-x]
        return dp[target]
