from collections import Counter
class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        if n==0: return len(tasks)
        cnt=Counter(tasks)
        maxf=max(cnt.values())
        num_max=sum(1 for v in cnt.values() if v==maxf)
        return max(len(tasks), (maxf-1)*(n+1)+num_max)
