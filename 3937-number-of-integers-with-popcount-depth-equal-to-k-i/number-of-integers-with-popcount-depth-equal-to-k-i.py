from math import comb
class Solution:
    def popcountDepth(self, n: int, k: int) -> int:
        if k==0: return 1
        bits=bin(n)[2:]; cnt=[0]*(len(bits)+2); ones=0
        for pos,ch in enumerate(bits):
            rem=len(bits)-pos-1
            if ch=='1':
                for t in range(rem+1): cnt[ones+t]+=comb(rem,t)
                ones+=1
        cnt[ones]+=1; cnt[1]-=1
        def depth(v):
            d=0
            while v!=1: v=bin(v).count('1'); d+=1
            return d
        return sum(c for j,c in enumerate(cnt) if j>=1 and depth(j)+1==k)
