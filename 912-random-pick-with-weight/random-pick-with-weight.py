import random, bisect
class Solution:
    def __init__(self, w):
        self.pre=[]
        s=0
        for x in w:
            s+=x
            self.pre.append(s)
        self.total=s
    def pickIndex(self) -> int:
        import random, bisect
        r = random.randint(1, self.total)
        return bisect.bisect_left(self.pre, r)
