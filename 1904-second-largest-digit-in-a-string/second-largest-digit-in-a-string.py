class Solution:
    def secondHighest(self, s: str) -> int:
        d=sorted({c for c in s if c.isdigit()},reverse=True)
        return int(d[1]) if len(d)>=2 else -1
