class Solution:
    def maxRotateFunction(self, nums: list[int]) -> int:
        n=len(nums); s=sum(nums); f=sum(i*x for i,x in enumerate(nums)); best=f
        for i in range(n-1,0,-1):
            f+=s-n*nums[i]; best=max(best,f)
        return best
