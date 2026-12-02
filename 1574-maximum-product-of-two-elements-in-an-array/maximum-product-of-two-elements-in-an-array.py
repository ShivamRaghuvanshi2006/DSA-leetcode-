class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        a=max(nums)
        nums.remove(a)
        b=max(nums)
        return (a-1)*(b-1)
