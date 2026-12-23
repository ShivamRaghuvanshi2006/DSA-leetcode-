class Solution:
    def countNoZeroPairs(self, n: int) -> int:
        digs=[int(c) for c in str(n)][::-1]
        def trans(mode,d,pos):
            if mode==0:
                if d==0: return 0
                return 1 if pos==0 else -1
            if mode==1:
                return 2 if d==0 else 1
            return 2 if d==0 else -1
        dp={(0,0,0):1}
        for pos,nd in enumerate(digs):
            ndp={}
            for (carry,ma,mb),cnt in dp.items():
                for da in range(10):
                    na=trans(ma,da,pos)
                    if na<0: continue
                    for db in range(10):
                        nb=trans(mb,db,pos)
                        if nb<0: continue
                        s=da+db+carry
                        if s%10!=nd: continue
                        nc=s//10; key=(nc,na,nb); ndp[key]=ndp.get(key,0)+cnt
            dp=ndp
        return sum(cnt for (carry,ma,mb),cnt in dp.items() if carry==0 and ma in (1,2) and mb in (1,2))
