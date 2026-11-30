class Solution:
    def countArrangement(self, n: int) -> int:
        from functools import lru_cache
        @lru_cache(None)
        def dfs(i, mask):
            if i>n:
                return 1
            c=0
            for v in range(1,n+1):
                if not (mask>>(v-1))&1 and (v%i==0 or i%v==0):
                    c+=dfs(i+1, mask|(1<<(v-1)))
            return c
        return dfs(1,0)
