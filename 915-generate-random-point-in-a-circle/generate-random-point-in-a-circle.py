class Solution:
    def __init__(self, radius: float, x_center: float, y_center: float):
        self.r=radius; self.x=x_center; self.y=y_center
    def randPoint(self) -> list[float]:
        import random, math
        ang=random.random()*2*math.pi; rad=self.r*math.sqrt(random.random())
        return [self.x+rad*math.cos(ang), self.y+rad*math.sin(ang)]