from collections import Counter
class Solution:
    def minimumPushes(self, word: str) -> int:
        f=sorted(Counter(word).values(), reverse=True)
        return sum((i//8+1)*v for i,v in enumerate(f))
