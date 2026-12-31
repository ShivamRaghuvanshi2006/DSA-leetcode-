class Solution:
    def minMoves(self, classroom: List[str], energy: int) -> int:
        from collections import deque
        m=len(classroom); n=len(classroom[0])
        start=None; litters=[]; lidx={}
        for i in range(m):
            for j in range(n):
                c=classroom[i][j]
                if c=='S': start=(i,j)
                elif c=='L': lidx[(i,j)]=len(litters); litters.append((i,j))
        L=len(litters)
        if L==0: return 0
        full=(1<<L)-1
        # nodes: ('cell' encoded int) x mask x energy remaining? BFS over (i,j,mask,rem) with dist; energy up to 50, cells 400, masks 1024 -> 400*1024*51 ~ 20M too big in worst but BFS with visited max rem per (i,j,mask)
        dist_best={}
        q=deque()
        si,sj=start
        q.append((si,sj,0,energy,0))
        dist_best[(si,sj,0)]=energy
        dirs=[(1,0),(-1,0),(0,1),(0,-1)]
        while q:
            i,j,mask,rem,d=q.popleft()
            if mask==full: return d
            if dist_best.get((i,j,mask),-1)>rem: continue
            for di,dj in dirs:
                ni,nj=i+di,j+dj
                if not (0<=ni<m and 0<=nj<n): continue
                cell=classroom[ni][nj]
                if cell=='X': continue
                nrem=rem-1
                if nrem<0: continue
                nmask=mask
                if cell=='L': nmask|=1<<lidx[(ni,nj)]
                if cell=='R': nrem=energy
                key=(ni,nj,nmask)
                if dist_best.get(key,-1)>=nrem: continue
                dist_best[key]=nrem
                q.append((ni,nj,nmask,nrem,d+1))
        return -1
