class NumArray:
    def __init__(self, nums):
        n=len(nums)
        self.n=n
        self.bit=[0]*(n+1)
        self.a=nums[:]
        for i,x in enumerate(nums):
            j=i+1
            while j<=n:
                self.bit[j]+=x
                j+=j&-j
    def _sum(self,i):
        s=0
        j=i+1
        while j>0:
            s+=self.bit[j]
            j-=j&-j
        return s
    def update(self, i, val):
        d=val-self.a[i]
        self.a[i]=val
        j=i+1
        while j<=self.n:
            self.bit[j]+=d
            j+=j&-j
    def sumRange(self, l, r):
        return self._sum(r)-(self._sum(l-1) if l else 0)
