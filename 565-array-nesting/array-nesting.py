class Solution:
    def arrayNesting(self, nums) -> int:
        vis=[0]*len(nums)
        best=0
        for i in range(len(nums)):
            if vis[i]: continue
            cur=i; c=0
            while not vis[cur]:
                vis[cur]=1
                cur=nums[cur]; c+=1
            best=max(best,c)
        return best
