from collections import Counter
class Solution:
    def countTrapezoids(self, points: list[list[int]]) -> int:
        MOD=10**9+7; s1=0; s2=0
        for c in Counter(p[1] for p in points).values():
            comb=c*(c-1)//2; s1+=comb; s2+=comb*comb
        return (s1*s1-s2)//2%MOD
