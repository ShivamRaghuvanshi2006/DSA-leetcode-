class Solution:
    def gameOfLife(self, board):
        m,n=len(board),len(board[0])
        def live(i,j):
            c=0
            for a in range(max(0,i-1),min(m,i+2)):
                for b in range(max(0,j-1),min(n,j+2)):
                    if (a,b)!=(i,j):
                        c+=board[a][b]&1
            return c
        for i in range(m):
            for j in range(n):
                c=live(i,j)
                if board[i][j]&1:
                    if c==2 or c==3:
                        board[i][j]|=2
                else:
                    if c==3:
                        board[i][j]|=2
        for i in range(m):
            for j in range(n):
                board[i][j]>>=1
