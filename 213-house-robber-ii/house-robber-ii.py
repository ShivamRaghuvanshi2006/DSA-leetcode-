class Solution:
    def rob(self, nums):
        def lin(a):
            p = 0
            c = 0
            for x in a:
                p, c = c, c if c > p + x else p + x
            return c
        n = len(nums)
        if n == 1:
            return nums[0]
        a = lin(nums[1:])
        b = lin(nums[:-1])
        return a if a > b else b