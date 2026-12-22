class OrderedStream:
    def __init__(self, n: int):
        self.a=['']*(n+1); self.ptr=1
    def insert(self, idKey: int, value: str) -> list[str]:
        self.a[idKey]=value; res=[]
        while self.ptr<len(self.a) and self.a[self.ptr]:
            res.append(self.a[self.ptr]); self.ptr+=1
        return res
