class Solution:
    def countIslands(self, grid: list[list[int]], k: int) -> int:
        m=len(grid); n=len(grid[0]) if m else 0; vis=bytearray(m*n); ans=0
        for i in range(m):
            for j in range(n):
                if grid[i][j]==0 or vis[i*n+j]: continue
                stack=[(i,j)]; vis[i*n+j]=1; s=0
                while stack:
                    x,y=stack.pop(); s+=grid[x][y]
                    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                        nx,ny=x+dx,y+dy
                        if 0<=nx<m and 0<=ny<n and grid[nx][ny]>0 and not vis[nx*n+ny]: vis[nx*n+ny]=1; stack.append((nx,ny))
                if s%k==0: ans+=1
        return ans
