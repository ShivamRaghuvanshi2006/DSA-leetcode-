from functools import lru_cache
class Solution:
    def shoppingOffers(self, price: list[int], special: list[list[int]], needs: list[int]) -> int:
        offers=[s for s in special if sum(p*c for p,c in zip(price,s[:-1]))>s[-1]]
        @lru_cache(None)
        def dfs(state):
            state=list(state)
            if all(x==0 for x in state): return 0
            ans=sum(p*c for p,c in zip(price,state))
            for o in offers:
                if all(o[i]<=state[i] for i in range(len(state))):
                    nxt=tuple(state[i]-o[i] for i in range(len(state)))
                    ans=min(ans,o[-1]+dfs(nxt))
            return ans
        return dfs(tuple(needs))
