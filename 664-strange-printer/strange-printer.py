from functools import lru_cache
class Solution:
    def strangePrinter(self, s: str) -> int:
        # compress consecutive duplicates
        t=[]
        for ch in s:
            if not t or t[-1]!=ch: t.append(ch)
        s=''.join(t); n=len(s)
        @lru_cache(None)
        def dfs(l,r):
            if l>r: return 0
            if l==r: return 1
            ans=dfs(l,r-1)+1
            for k in range(l,r):
                if s[k]==s[r]:
                    ans=min(ans,dfs(l,k)+dfs(k+1,r-1))
            return ans
        return dfs(0,n-1)
