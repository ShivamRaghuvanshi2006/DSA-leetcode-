class Solution:
    def getMaxRepetitions(self, s1: str, n1: int, s2: str, n2: int) -> int:
        L=len(s2); trans=[]
        for p in range(L):
            idx=p; cnt=0
            for ch in s1:
                if ch==s2[idx]:
                    idx+=1
                    if idx==L: idx=0; cnt+=1
            trans.append((cnt,idx))
        seen={}; pos=0; total=0; i=0; skipped=False
        while i<n1:
            if not skipped and pos in seen:
                pi,pc=seen[pos]; cyc_i=i-pi; cyc_c=total-pc
                if cyc_i>0 and cyc_c>0:
                    reps=(n1-i)//cyc_i
                    if reps>0:
                        total+=reps*cyc_c; i+=reps*cyc_i; skipped=True; continue
                skipped=True
            seen[pos]=(i,total)
            cnt,pos=trans[pos]; total+=cnt; i+=1
        return total//n2