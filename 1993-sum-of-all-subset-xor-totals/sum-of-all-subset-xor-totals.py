class Solution:
    def subsetXORSum(self, nums: list[int]) -> int:
        from functools import reduce
        from operator import or_
        return reduce(or_, nums) * (1 << (len(nums) - 1))