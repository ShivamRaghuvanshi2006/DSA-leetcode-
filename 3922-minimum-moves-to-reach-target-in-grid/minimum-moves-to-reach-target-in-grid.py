class Solution:
    def minMoves(self, sx: int, sy: int, tx: int, ty: int) -> int:
        x,y=tx,ty; steps=0
        while (x,y)!=(sx,sy):
            if x<sx or y<sy: return -1
            steps+=1
            if x==y:
                if sx==0 and sy>0: x=0
                elif sy==0 and sx>0: y=0
                else: return -1
            elif x>y:
                if x>=2*y:
                    if x%2: return -1
                    x//=2
                else: x-=y
            else:
                if y>=2*x:
                    if y%2: return -1
                    y//=2
                else: y-=x
        return steps
