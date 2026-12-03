class Solution:
    def getSneakyNumbers(self, nums):
        from collections import Counter
        c = Counter(nums)
        return [k for k, v in c.items() if v == 2]