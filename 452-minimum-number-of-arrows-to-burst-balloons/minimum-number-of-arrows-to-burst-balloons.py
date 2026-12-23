class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key=lambda x:x[1]); arrows=0; pos=None
        for s,e in points:
            if pos is None or s>pos:
                arrows+=1; pos=e
        return arrows
