class Solution:
    def check(self, nums: list[int]) -> bool:
        return nums==sorted(nums) or any(nums[i:]+nums[:i]==sorted(nums) for i in range(len(nums)))
