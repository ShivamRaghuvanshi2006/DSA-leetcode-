import math
class Solution:
    def gcdSum(self, nums: list[int]) -> int:
        mx=0
        pg=[]
        for v in nums:
            if v>mx: mx=v
            pg.append(math.gcd(v,mx))
        pg.sort()
        i,j=0,len(pg)-1
        s=0
        while i<j:
            s+=math.gcd(pg[i],pg[j])
            i+=1; j-=1
        return s
