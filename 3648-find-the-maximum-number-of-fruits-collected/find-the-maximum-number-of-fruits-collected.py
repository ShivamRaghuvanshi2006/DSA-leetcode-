class Solution:
    def maxCollectedFruits(self, fruits) -> int:
        n=len(fruits)
        diag=sum(fruits[i][i] for i in range(n))
        NEG=-1
        dp2=[[-1]*n for _ in range(n)]
        if n>1:
            dp2[0][n-1]=fruits[0][n-1]
            for i in range(n-1):
                row=dp2[i]; nrow=dp2[i+1]
                for j in range(i+1,n):
                    cur=row[j]
                    if cur<0: continue
                    for nj in (j-1,j,j+1):
                        if nj<0 or nj>=n or nj<i+1: continue
                        add=0 if nj==i+1 else fruits[i+1][nj]
                        v=cur+add
                        if v>nrow[nj]: nrow[nj]=v
        ans2=0
        for i in range(n): ans2=max(ans2, dp2[i][i])
        dp3=[[-1]*n for _ in range(n)]
        if n>1:
            dp3[n-1][0]=fruits[n-1][0]
            for j in range(n-1):
                for i in range(j+1,n):
                    cur=dp3[i][j]
                    if cur<0: continue
                    nj=j+1
                    for ni in (i-1,i,i+1):
                        if ni<0 or ni>=n or ni<nj: continue
                        add=0 if ni==nj else fruits[ni][nj]
                        v=cur+add
                        if v>dp3[ni][nj]: dp3[ni][nj]=v
        ans3=0
        for i in range(n): ans3=max(ans3, dp3[i][i])
        return diag+ans2+ans3
