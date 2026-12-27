class Solution:
    def canMeasureWater(self, x: int, y: int, target: int) -> bool:
        import math
        return target<=x+y and target%math.gcd(x,y)==0