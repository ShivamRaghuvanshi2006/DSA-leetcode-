class Solution:
    def countMaxOrSubsets(self, nums):
        target = 0
        for x in nums:
            target |= x
        n = len(nums)
        c = 0
        for mask in range(1, 1 << n):
            o = 0
            m = mask
            i = 0
            while m:
                if m & 1:
                    o |= nums[i]
                i += 1
                m >>= 1
            if o == target:
                c += 1
        return c