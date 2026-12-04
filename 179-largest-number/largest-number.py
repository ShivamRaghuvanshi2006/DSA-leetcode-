from functools import cmp_to_key
class Solution:
    def largestNumber(self, nums):
        s = list(map(str, nums))
        s.sort(key=cmp_to_key(lambda a, b: -1 if a+b > b+a else 1))
        r = str().join(s)
        return chr(48) if r[0] == chr(48) else r