class Solution:
    def maxFreqSum(self, s: str) -> int:
        from collections import Counter
        c = Counter(s)
        v = max([c[ch] for ch in 'aeiou' if ch in c] or [0])
        co = max([v2 for ch, v2 in c.items() if ch not in 'aeiou'] or [0])
        return v + co