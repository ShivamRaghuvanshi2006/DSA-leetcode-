class Codec:
    def __init__(self):
        self.d={}
        self.i=0
    def encode(self, longUrl: str) -> str:
        self.i+=1
        k=str(self.i)
        self.d[k]=longUrl
        return k
    def decode(self, shortUrl: str) -> str:
        return self.d[shortUrl]
