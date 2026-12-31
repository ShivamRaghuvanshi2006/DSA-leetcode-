class Solution:
    def maxNumberOfFamilies(self, n: int, reservedSeats: list[list[int]]) -> int:
        from collections import defaultdict
        rows=defaultdict(set)
        for r,s in reservedSeats:
            rows[r].add(s)
        ans=2*(n-len(rows))
        blocks=[{2,3,4,5},{4,5,6,7},{6,7,8,9}]
        for st in rows.values():
            free=[blocks[i].isdisjoint(st) for i in range(3)]
            if free[0] and free[2]:
                ans+=2
            elif any(free):
                ans+=1
        return ans
