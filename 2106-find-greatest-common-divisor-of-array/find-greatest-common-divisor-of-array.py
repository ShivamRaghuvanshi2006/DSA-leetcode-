import math
class Solution:
    def findGCD(self, nums) -> int:
        return math.gcd(min(nums),max(nums))
