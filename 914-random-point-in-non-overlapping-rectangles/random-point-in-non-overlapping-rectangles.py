import random, bisect
class Solution:
    def __init__(self, rects: list[list[int]]):
        self.rects=rects
        self.prefix=[]
        s=0
        for a,b,x,y in rects:
            s+=(x-a+1)*(y-b+1)
            self.prefix.append(s)
        self.total=s
    def pick(self) -> list[int]:
        r=random.randint(1,self.total)
        i=bisect.bisect_left(self.prefix,r)
        a,b,x,y=self.rects[i]
        prev=self.prefix[i-1] if i>0 else 0
        offset=r-prev-1
        w=x-a+1
        return [a+offset%w, b+offset//w]
