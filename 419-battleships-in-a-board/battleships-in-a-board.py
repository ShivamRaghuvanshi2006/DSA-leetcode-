class Solution:
    def countBattleships(self, board: list[list[str]]) -> int:
        cnt=0
        for i,row in enumerate(board):
            for j,ch in enumerate(row):
                if ch=='X' and (i==0 or board[i-1][j]=='.') and (j==0 or row[j-1]=='.'):
                    cnt+=1
        return cnt
