class Solution:
    def makesquare(self, matchsticks: list[int]) -> bool:
        total=sum(matchsticks)
        if total%4: return False
        side=total//4; matchsticks.sort(reverse=True)
        if matchsticks[0]>side: return False
        sides=[0]*4
        def dfs(i):
            if i==len(matchsticks): return True
            seen=set()
            for k in range(4):
                if sides[k]+matchsticks[i]<=side and sides[k] not in seen:
                    seen.add(sides[k]); sides[k]+=matchsticks[i]
                    if dfs(i+1): return True
                    sides[k]-=matchsticks[i]
                    if sides[k]==0: break
            return False
        return dfs(0)