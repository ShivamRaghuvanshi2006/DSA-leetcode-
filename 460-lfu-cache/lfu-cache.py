class LFUCache:
    def __init__(self, capacity: int):
        from collections import OrderedDict
        self.cap=capacity; self.val={}; self.freq={}; self.groups={}; self.minf=0
    def _touch(self,key):
        f=self.freq[key]; g=self.groups[f]; del g[key]
        if not g:
            del self.groups[f]
            if self.minf==f: self.minf+=1
        nf=f+1; self.freq[key]=nf; self.groups.setdefault(nf,OrderedDict())[key]=1
    def get(self, key: int) -> int:
        if key not in self.val: return -1
        self._touch(key); return self.val[key]
    def put(self, key: int, value: int) -> None:
        if self.cap==0: return
        if key in self.val:
            self.val[key]=value; self._touch(key); return
        if len(self.val)>=self.cap:
            old,_=self.groups[self.minf].popitem(last=False)
            if not self.groups[self.minf]: del self.groups[self.minf]
            del self.val[old]; del self.freq[old]
        from collections import OrderedDict
        self.val[key]=value; self.freq[key]=1; self.groups.setdefault(1,OrderedDict())[key]=1; self.minf=1