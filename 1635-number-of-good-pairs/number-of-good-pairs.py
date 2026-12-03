class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        from collections import Counter
        return sum(v*(v-1)//2 for v in Counter(nums).values())