class Solution:
    def slowestKey(self, releaseTimes: list[int], keysPressed: str) -> str:
        best_d=-1; best=''
        prev=0
        for t,k in zip(releaseTimes,keysPressed):
            d=t-prev; prev=t
            if d>best_d or (d==best_d and k>best): best_d=d; best=k
        return best
