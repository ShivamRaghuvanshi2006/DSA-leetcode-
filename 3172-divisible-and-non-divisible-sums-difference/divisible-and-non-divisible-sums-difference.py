class Solution:
    def differenceOfSums(self, n: int, m: int) -> int:
        s = n*(n+1)//2
        k = n//m
        num2 = m*k*(k+1)//2
        return s - 2*num2