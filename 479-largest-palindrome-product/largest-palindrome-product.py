class Solution:
    def largestPalindrome(self, n: int) -> int:
        if n==1: return 9
        hi=10**n-1; lo=10**(n-1)
        import math
        for pref in range(hi,lo-1,-1):
            p=int(str(pref)+str(pref)[::-1])
            a_min=max(lo, math.ceil(p/hi))
            for a in range(hi, max(a_min, int(p**0.5))-1, -1):
                if p%a==0 and lo<=p//a<=hi: return p%1337
        return 0