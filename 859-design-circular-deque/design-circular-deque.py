class MyCircularDeque:
    def __init__(self, k: int):
        self.q=[0]*k; self.k=k; self.head=0; self.size=0
    def insertFront(self, value: int) -> bool:
        if self.isFull(): return False
        self.head=(self.head-1)%self.k; self.q[self.head]=value; self.size+=1; return True
    def insertLast(self, value: int) -> bool:
        if self.isFull(): return False
        self.q[(self.head+self.size)%self.k]=value; self.size+=1; return True
    def deleteFront(self) -> bool:
        if self.isEmpty(): return False
        self.head=(self.head+1)%self.k; self.size-=1; return True
    def deleteLast(self) -> bool:
        if self.isEmpty(): return False
        self.size-=1; return True
    def getFront(self) -> int:
        return -1 if self.isEmpty() else self.q[self.head]
    def getRear(self) -> int:
        return -1 if self.isEmpty() else self.q[(self.head+self.size-1)%self.k]
    def isEmpty(self) -> bool:
        return self.size==0
    def isFull(self) -> bool:
        return self.size==self.k
