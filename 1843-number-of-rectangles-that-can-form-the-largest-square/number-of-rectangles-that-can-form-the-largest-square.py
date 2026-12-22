class Solution:
    def countGoodRectangles(self, rectangles: list[list[int]]) -> int:
        m=max(min(a,b) for a,b in rectangles)
        return sum(1 for a,b in rectangles if min(a,b)==m)
