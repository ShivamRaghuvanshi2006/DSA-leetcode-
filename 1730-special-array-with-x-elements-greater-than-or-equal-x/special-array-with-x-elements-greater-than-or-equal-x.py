class Solution:
    def specialArray(self, nums: list[int]) -> int:
        for x in range(len(nums)+1):
            if sum(1 for v in nums if v>=x)==x: return x
        return -1
