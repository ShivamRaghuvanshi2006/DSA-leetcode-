class Solution:
    def findPaths(self, m: int, n: int, maxMove: int, sr: int, sc: int) -> int:
        MOD=10**9+7
        dp=[[0]*n for _ in range(m)]
        dp[sr][sc]=1
        ans=0
        for _ in range(maxMove):
            nd=[[0]*n for _ in range(m)]
            for i in range(m):
                for j in range(n):
                    v=dp[i][j]
                    if not v: continue
                    for di,dj in ((1,0),(-1,0),(0,1),(0,-1)):
                        ni,nj=i+di,j+dj
                        if ni<0 or ni>=m or nj<0 or nj>=n:
                            ans=(ans+v)%MOD
                        else:
                            nd[ni][nj]=(nd[ni][nj]+v)%MOD
            dp=nd
        return ans
