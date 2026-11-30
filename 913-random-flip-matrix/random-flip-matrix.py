import random
class Solution:
    def __init__(self, m: int, n: int):
        self.m=m
        self.n=n
        self.total=m*n
        self.map={}
    def flip(self) -> list[int]:
        x = random.randrange(self.total)
        self.total-=1
        idx = self.map.get(x, x)
        last = self.map.get(self.total, self.total)
        self.map[x]=last
        return [idx // self.n, idx % self.n]
    def reset(self) -> None:
        self.total=self.m*self.n
        self.map.clear()
