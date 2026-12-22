class Solution:
    def minOperations(self, s: str) -> int:
        a=sum(1 for i,c in enumerate(s) if c!=str(i%2))
        return min(a,len(s)-a)
