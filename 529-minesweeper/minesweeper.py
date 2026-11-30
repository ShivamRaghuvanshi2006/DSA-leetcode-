class Solution:
    def updateBoard(self, board, click):
        m,n=len(board),len(board[0])
        r,c=click
        if board[r][c]=='M':
            board[r][c]='X'
            return board
        def count(r,c):
            k=0
            for dr in (-1,0,1):
                for dc in (-1,0,1):
                    if dr==0 and dc==0: continue
                    nr,nc=r+dr,c+dc
                    if 0<=nr<m and 0<=nc<n and board[nr][nc]=='M':
                        k+=1
            return k
        stack=[(r,c)]
        seen=set()
        while stack:
            r,c=stack.pop()
            if (r,c) in seen: continue
            seen.add((r,c))
            if board[r][c]!='E': continue
            k=count(r,c)
            if k>0:
                board[r][c]=str(k)
            else:
                board[r][c]='B'
                for dr in (-1,0,1):
                    for dc in (-1,0,1):
                        if dr==0 and dc==0: continue
                        nr,nc=r+dr,c+dc
                        if 0<=nr<m and 0<=nc<n and board[nr][nc]=='E' and (nr,nc) not in seen:
                            stack.append((nr,nc))
        return board
