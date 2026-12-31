class Solution:
    def stoneGameIX(self, stones: list[int]) -> bool:
        c=[0,0,0]
        for x in stones:
            c[x%3]+=1
        c0=c[0]
        for s in (1,2):
            if c[s]==0:
                continue
            rem1,rem2=c[1],c[2]
            k=0
            while True:
                if k==0:
                    need=s
                elif k==1:
                    need=s
                else:
                    need=(3-s) if k%2==0 else s
                if need==1:
                    if rem1==0:
                        break
                    rem1-=1
                else:
                    if rem2==0:
                        break
                    rem2-=1
                k+=1
            if rem1==0 and rem2==0:
                continue
            if (k+c0)%2==1:
                return True
        return False
