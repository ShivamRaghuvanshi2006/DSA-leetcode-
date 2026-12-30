from collections import deque
class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        rq=deque(i for i,c in enumerate(senate) if c=='R')
        dq=deque(i for i,c in enumerate(senate) if c=='D')
        n=len(senate)
        while rq and dq:
            r=rq.popleft(); d=dq.popleft()
            if r<d: rq.append(r+n)
            else: dq.append(d+n)
        return "Radiant" if rq else "Dire"
