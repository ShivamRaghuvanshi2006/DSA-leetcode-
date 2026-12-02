import bisect
class Solution:
    def sumAndMultiply(self, s: str, queries: list[list[int]]) -> list[int]:
        MOD = 10**9+7
        pos = []
        vals = []
        for i,ch in enumerate(s):
            if ch != '0':
                pos.append(i)
                vals.append(ord(ch)-48)
        m = len(vals)
        P = [0]*(m+1)
        for i,v in enumerate(vals):
            P[i+1] = (P[i]*10+v)%MOD
        pow10 = [1]*(m+1)
        for i in range(m):
            pow10[i+1] = (pow10[i]*10)%MOD
        pref = [0]*(m+1)
        for i,v in enumerate(vals):
            pref[i+1]=pref[i]+v
        ans=[]
        for l,r in queries:
            L = bisect.bisect_left(pos, l)
            R = bisect.bisect_right(pos, r)-1
            if L>R:
                ans.append(0)
            else:
                length = R-L+1
                x = (P[R+1]-P[L]*pow10[length])%MOD
                sm = pref[R+1]-pref[L]
                ans.append((x*sm)%MOD)
        return ans
