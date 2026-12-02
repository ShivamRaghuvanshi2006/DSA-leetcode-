class Solution:
    def sumAndMultiply(self, n: int) -> int:
        s = ''.join(ch for ch in str(n) if ch != '0')
        if not s:
            return 0
        x = int(s)
        sm = sum(int(ch) for ch in s)
        return x * sm
