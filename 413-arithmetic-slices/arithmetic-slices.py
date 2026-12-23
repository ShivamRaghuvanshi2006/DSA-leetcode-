class Solution:
    def numberOfArithmeticSlices(self, nums: list[int]) -> int:
        curv=0; total=0
        for i in range(2,len(nums)):
            if nums[i]-nums[i-1]==nums[i-1]-nums[i-2]:
                curv+=1; total+=curv
            else: curv=0
        return total
