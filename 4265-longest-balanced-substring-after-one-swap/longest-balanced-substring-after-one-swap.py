from bisect import bisect_left,bisect_right
from collections import defaultdict
class Solution:
    def longestBalanced(self, s: str) -> int:
        n=len(s); total1=s.count('1'); total0=n-total1
        first1=s.find('1'); last1=s.rfind('1'); first0=s.find('0'); last0=s.rfind('0')
        pos=defaultdict(list); pref=0; pos[0].append(0)
        for i,ch in enumerate(s,1):
            pref+=1 if ch=='1' else -1; pos[pref].append(i)
        pref=0; ans=0
        prefs=[0]
        for ch in s: prefs.append(prefs[-1]+(1 if ch=='1' else -1))
        for j in range(n+1):
            pj=prefs[j]
            # d=0
            L=pos.get(pj,[])
            if L and L[0]<j: ans=max(ans,j-L[0])
            # d=-2, need pj+2, need a 1 outside
            if total1>0:
                L=pos.get(pj+2,[])
                if L:
                    cand=[]
                    if L[0]<j: cand.append(L[0])
                    k=bisect_right(L,first1)
                    if k<len(L) and L[k]<j: cand.append(L[k])
                    for i in cand:
                        if not (i<=first1 and j>last1): ans=max(ans,j-i)
            # d=2, need pj-2, need a 0 outside
            if total0>0:
                L=pos.get(pj-2,[])
                if L:
                    cand=[]
                    if L[0]<j: cand.append(L[0])
                    k=bisect_right(L,first0)
                    if k<len(L) and L[k]<j: cand.append(L[k])
                    for i in cand:
                        if not (i<=first0 and j>last0): ans=max(ans,j-i)
        return ans
