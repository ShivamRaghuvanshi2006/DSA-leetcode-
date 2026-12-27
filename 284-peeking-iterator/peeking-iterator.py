class PeekingIterator:
    def __init__(self, iterator):
        self.it=iterator; self._peeked=None; self._has=False
    def peek(self):
        if not self._has:
            self._peeked=self.it.next(); self._has=True
        return self._peeked
    def next(self):
        if self._has:
            v=self._peeked; self._peeked=None; self._has=False; return v
        return self.it.next()
    def hasNext(self):
        return self._has or self.it.hasNext()