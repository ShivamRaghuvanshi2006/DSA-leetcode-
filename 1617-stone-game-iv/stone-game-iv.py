class Solution:
    def winnerSquareGame(self, n: int) -> bool:
        win=[False]*(n+1)
        sq=[i*i for i in range(1,int(n**0.5)+1)]
        for s in range(1,n+1):
            for q in sq:
                if q>s: break
                if not win[s-q]:
                    win[s]=True; break
        return win[n]
