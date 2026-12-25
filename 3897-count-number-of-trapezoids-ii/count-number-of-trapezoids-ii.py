from math import gcd
from collections import defaultdict,Counter
class Solution:
    def countTrapezoids(self, points: list[list[int]]) -> int:
        MOD=10**9+7; n=len(points); buckets=defaultdict(list); mid_groups=defaultdict(list)
        for i in range(n):
            xi,yi=points[i]
            for j in range(i+1,n):
                xj,yj=points[j]; dy=yj-yi; dx=xj-xi; g=gcd(dx,dy); dy//=g; dx//=g
                if dx<0 or (dx==0 and dy<0): dy=-dy; dx=-dx
                slope=(dy,dx); buckets[slope].append((i,j)); mid_groups[(xi+xj,yi+yj)].append(slope)
        total=0
        for slope,segs in buckets.items():
            dy,dx=slope; k=len(segs); valid=k*(k-1)//2; pc={}; lines={}
            for i,j in segs:
                pc[i]=pc.get(i,0)+1; pc[j]=pc.get(j,0)+1
                lk=dx*points[i][1]-dy*points[i][0]
                if lk in lines: lines[lk].add(i); lines[lk].add(j)
                else: lines[lk]={i,j}
            valid-=sum(c*(c-1)//2 for c in pc.values())
            for pts in lines.values():
                s=len(pts); sl=s*(s-1)//2; valid-=(sl*(sl-1)//2 - s*((s-1)*(s-2)//2))
            total+=valid
        para=0
        for slopes in mid_groups.values():
            k=len(slopes); para+=k*(k-1)//2 - sum(c*(c-1)//2 for c in Counter(slopes).values())
        return (total-para)%MOD
