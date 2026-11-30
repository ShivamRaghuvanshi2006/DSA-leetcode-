class Solution:
    def updateMatrix(self, mat):
        from collections import deque
        m,n=len(mat),len(mat[0])
        d=[[ -1]*n for _ in range(m)]
        q=deque()
        for i in range(m):
            for j in range(n):
                if mat[i][j]==0:
                    d[i][j]=0
                    q.append((i,j))
        while q:
            i,j=q.popleft()
            for di,dj in ((1,0),(-1,0),(0,1),(0,-1)):
                ni,nj=i+di,j+dj
                if 0<=ni<m and 0<=nj<n and d[ni][nj]==-1:
                    d[ni][nj]=d[i][j]+1
                    q.append((ni,nj))
        return d
