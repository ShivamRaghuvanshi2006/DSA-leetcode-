class Solution:
    def nearestValidPoint(self, x: int, y: int, points: list[list[int]]) -> int:
        best=-1; bd=10**9
        for i,(a,b) in enumerate(points):
            if a==x or b==y:
                d=abs(a-x)+abs(b-y)
                if d<bd: bd=d; best=i
        return best
