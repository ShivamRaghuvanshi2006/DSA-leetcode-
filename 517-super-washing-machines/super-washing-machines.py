class Solution:
    def findMinMoves(self, machines: list[int]) -> int:
        s = sum(machines)
        n = len(machines)
        if s % n != 0:
            return -1
        avg = s // n
        ans = 0
        bal = 0
        for m in machines:
            bal += m - avg
            ans = max(ans, abs(bal), m - avg)
        return ans
