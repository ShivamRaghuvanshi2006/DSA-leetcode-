class Solution:
    def leastBricks(self, wall) -> int:
        from collections import Counter
        c=Counter()
        for row in wall:
            s=0
            for b in row[:-1]:
                s+=b
                c[s]+=1
        if not c: return len(wall)
        return len(wall)-max(c.values())
