class Solution:
    def maxWidthOfVerticalArea(self, points: list[list[int]]) -> int:
        xs=sorted(p[0] for p in points)
        return max(b-a for a,b in zip(xs,xs[1:]))
