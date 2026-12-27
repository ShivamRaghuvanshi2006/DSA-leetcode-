class Solution:
    def canIWin(self, maxChoosableInteger: int, desiredTotal: int) -> bool:
        m=maxChoosableInteger
        if m*(m+1)//2<desiredTotal: return False
        from functools import lru_cache
        @lru_cache(None)
        def win(mask,total):
            for i in range(m):
                if not (mask>>i)&1:
                    if total+i+1>=desiredTotal: return True
                    if not win(mask|(1<<i), total+i+1): return True
            return False
        return win(0,0)