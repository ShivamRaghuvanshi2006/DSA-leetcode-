import bisect
class Solution:
    def sumAndMultiply(self, s: str, queries):
        MOD=10**9+7
        pos=[]
        dig=[]
        for i,ch in enumerate(s):
            if ch!='0':
                pos.append(i)
                dig.append(ord(ch)-48)
        n=len(pos)
        prefS=[0]*(n+1)
        prefX=[0]*(n+1)
        for i,d in enumerate(dig):
            prefS[i+1]=prefS[i]+d
            prefX[i+1]=(prefX[i]*10+d)%MOD
        pw=[1]*(n+1)
        for i in range(1,n+1):
            pw[i]=pw[i-1]*10%MOD
        ans=[]
        for l,r in queries:
            L=bisect.bisect_left(pos,l)
            R=bisect.bisect_right(pos,r)-1
            if L>R:
                ans.append(0)
                continue
            S=prefS[R+1]-prefS[L]
            x=(prefX[R+1]-prefX[L]*pw[R-L+1])%MOD
            ans.append((x*(S%MOD))%MOD)
        return ans
