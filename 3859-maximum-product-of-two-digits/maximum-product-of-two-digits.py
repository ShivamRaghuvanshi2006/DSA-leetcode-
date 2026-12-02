class Solution:
    def maxProduct(self, n: int) -> int:
        d=list(map(int,str(n)))
        d.sort()
        return d[-1]*d[-2]
