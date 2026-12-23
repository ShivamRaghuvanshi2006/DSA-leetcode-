class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        res=[]
        for x in nums:
            i=abs(x)-1
            if nums[i]<0: res.append(i+1)
            else: nums[i]=-nums[i]
        return res
