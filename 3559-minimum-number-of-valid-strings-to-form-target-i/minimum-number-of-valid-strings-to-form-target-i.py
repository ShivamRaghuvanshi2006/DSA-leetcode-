class Solution:
    def minValidStrings(self, words, target):
        MOD1=1000000007
        MOD2=1000000009
        BASE=911382
        pref=set()
        maxL=0
        for w in words:
            h1=0
            h2=0
            if len(w)>maxL: maxL=len(w)
            for ch in w:
                o=ord(ch)
                h1=(h1*BASE+o)%MOD1
                h2=(h2*BASE+o)%MOD2
                pref.add((h1,h2))
        n=len(target)
        p1=[0]*(n+1)
        p2=[0]*(n+1)
        pw1=[1]*(n+1)
        pw2=[1]*(n+1)
        for i,ch in enumerate(target):
            o=ord(ch)
            p1[i+1]=(p1[i]*BASE+o)%MOD1
            p2[i+1]=(p2[i]*BASE+o)%MOD2
            pw1[i+1]=pw1[i]*BASE%MOD1
            pw2[i+1]=pw2[i]*BASE%MOD2
        ml=[0]*n
        for i in range(n):
            lo=0
            hi=n-i
            if hi>maxL: hi=maxL
            while lo<hi:
                mid=(lo+hi+1)//2
                a=(p1[i+mid]-p1[i]*pw1[mid])%MOD1
                b=(p2[i+mid]-p2[i]*pw2[mid])%MOD2
                if (a,b) in pref: lo=mid
                else: hi=mid-1
            ml[i]=lo
        if ml[0]==0: return -1
        jumps=0
        cur=0
        far=0
        for i in range(n):
            if i>far: return -1
            v=i+ml[i]
            if v>far: far=v
            if far>=n: return jumps+1
            if i==cur:
                jumps+=1
                cur=far
        return -1