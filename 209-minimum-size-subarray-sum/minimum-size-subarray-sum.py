class Solution:
    def minSubArrayLen(self, target, nums):
        l = 0
        total = 0
        ans = 10 ** 9
        for r, v in enumerate(nums):
            total += v
            while total >= target:
                m = r - l + 1
                if m < ans:
                    ans = m
                total -= nums[l]
                l += 1
        return 0 if ans == 10 ** 9 else ans