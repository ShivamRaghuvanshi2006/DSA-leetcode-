class Solution:
    def minElement(self, nums):
        return min(sum(map(int, str(x))) for x in nums)