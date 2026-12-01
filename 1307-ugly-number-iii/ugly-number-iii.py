import math
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = a // __import__('math').gcd(a, b) * b
        bc = b // __import__('math').gcd(b, c) * c
        ac = a // __import__('math').gcd(a, c) * c
        abc = ab // __import__('math').gcd(ab, c) * c
        def count(x):
            return x//a + x//b + x//c - x//ab - x//bc - x//ac + x//abc
        lo, hi = 1, 2*10**9
        while lo < hi:
            mid = (lo+hi)//2
            if count(mid) >= n:
                hi = mid
            else:
                lo = mid+1
        return lo
