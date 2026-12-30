class Solution:
    def minSteps(self, n: int) -> int:
        ans=0; d=2; x=n
        while d*d<=x:
            while x%d==0:
                ans+=d; x//=d
            d+=1
        if x>1: ans+=x
        return ans
