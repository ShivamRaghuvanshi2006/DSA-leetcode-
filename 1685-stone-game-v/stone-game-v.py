class Solution:
    def stoneGameV(self, stoneValue: list[int]) -> int:
        n=len(stoneValue)
        if n<=1:
            return 0
        pref=[0]*(n+1)
        for i,v in enumerate(stoneValue):
            pref[i+1]=pref[i]+v
        dp=[[0]*n for _ in range(n)]
        NEG=-10**30
        leftPtr=list(range(n))
        bestLeft=[NEG]*n
        rightPtr=[r-1 for r in range(n)]
        bestRight=[NEG]*n
        for length in range(2,n+1):
            for l in range(n-length+1):
                r=l+length-1
                total=pref[l]+pref[r+1]
                p=leftPtr[l]
                while p<r and 2*pref[p+1]<total:
                    g=pref[p+1]+(dp[l][p] if p>l else 0)
                    if g>bestLeft[l]:
                        bestLeft[l]=g
                    p+=1
                leftPtr[l]=p
                best=NEG
                if bestLeft[l]!=NEG:
                    cand=bestLeft[l]-pref[l]
                    if cand>best:
                        best=cand
                rp=rightPtr[r]
                while rp>=l and 2*pref[rp+1]>total:
                    h=(dp[rp+1][r] if rp+1<r else 0)-pref[rp+1]
                    if h>bestRight[r]:
                        bestRight[r]=h
                    rp-=1
                rightPtr[r]=rp
                if bestRight[r]!=NEG:
                    cand=pref[r+1]+bestRight[r]
                    if cand>best:
                        best=cand
                if p<r and 2*pref[p+1]==total:
                    leftSum=pref[p+1]-pref[l]
                    sub=dp[p+1][r] if p+1<r else 0
                    sub2=dp[l][p] if p>l else 0
                    cand=leftSum+(sub if sub>=sub2 else sub2)
                    if cand>best:
                        best=cand
                dp[l][r]=best if best!=NEG else 0
        return dp[0][n-1]
