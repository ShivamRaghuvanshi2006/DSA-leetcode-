from collections import Counter
class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        diff=[i for i in range(len(s1)) if s1[i]!=s2[i]]
        return len(diff)<=2 and Counter(s1)==Counter(s2)
