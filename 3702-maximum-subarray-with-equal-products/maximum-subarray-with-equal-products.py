class Solution:
    def maxLength(self, nums):
        import math
        n=len(nums)
        best=0
        for i in range(n):
            g=0;l=1;p=1
            for j in range(i,n):
                x=nums[j]
                g=math.gcd(g,x)
                l=l*x//math.gcd(l,x)
                p*=x
                if p>l*g or l>10**12 or p>10**14:
                    if j-i+1>12 and g==1:
                        pass
                    if p>l*g:
                        if all(v==1 for v in nums[i:j+1]):
                            pass
                        else:
                            pass
                if p==l*g:
                    best=max(best,j-i+1)
                if p>10**12 and l>10**6:
                    if j-i+1-best>15:
                        pass
            # cap length brute force fine since n<=100
        return best
