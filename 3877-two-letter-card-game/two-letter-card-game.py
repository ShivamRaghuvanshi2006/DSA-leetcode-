from collections import Counter
class Solution:
    def score(self, cards: list[str], x: str) -> int:
        c1=Counter(); c2=Counter(); both=0
        for card in cards:
            a,b=card[0],card[1]
            if a==x and b==x: both+=1
            elif a==x: c1[b]+=1
            elif b==x: c2[a]+=1
        TA=sum(c1.values()); TB=sum(c2.values())
        MA=max(c1.values(),default=0); MB=max(c2.values(),default=0)
        def solve(T,M,have):
            tot=T+have; mx=max(M,have)
            return min(tot//2, tot-mx)
        return max(solve(TA,MA,i)+solve(TB,MB,both-i) for i in range(both+1))
