class NestedIterator:
    def __init__(self, nestedList):
        self.stack=list(reversed(nestedList))
    def next(self) -> int:
        return self.stack.pop().getInteger()
    def hasNext(self) -> bool:
        while self.stack:
            top=self.stack[-1]
            if top.isInteger(): return True
            lst=top.getList(); self.stack.pop(); self.stack.extend(reversed(lst))
        return False