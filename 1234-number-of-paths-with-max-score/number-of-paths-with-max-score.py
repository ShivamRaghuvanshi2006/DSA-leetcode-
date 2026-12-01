class Solution:
    def pathsWithMaxScore(self, board):
        MOD = 10**9+7
        n = len(board)
        NEG = -10**18
        score = [[NEG]*n for _ in range(n)]
        cnt = [[0]*n for _ in range(n)]
        score[n-1][n-1] = 0
        cnt[n-1][n-1] = 1
        for i in range(n-1, -1, -1):
            for j in range(n-1, -1, -1):
                if i==n-1 and j==n-1:
                    continue
                if board[i][j]=='X':
                    continue
                best = NEG
                ways = 0
                for di,dj in ((1,0),(0,1),(1,1)):
                    ni, nj = i+di, j+dj
                    if ni<n and nj<n and score[ni][nj]!=NEG:
                        if score[ni][nj]>best:
                            best=score[ni][nj]
                            ways=cnt[ni][nj]
                        elif score[ni][nj]==best:
                            ways=(ways+cnt[ni][nj])%MOD
                if best==NEG:
                    continue
                add = 0 if board[i][j] in ('E','S') else int(board[i][j])
                score[i][j]=best+add
                cnt[i][j]=ways%MOD
        if score[0][0]==NEG:
            return [0,0]
        return [score[0][0], cnt[0][0]%MOD]
