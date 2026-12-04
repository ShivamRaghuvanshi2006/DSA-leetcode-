class Solution:
    def diffWaysToCompute(self, expression):
        from functools import lru_cache
        @lru_cache(None)
        def f(s):
            res=[]
            for i,ch in enumerate(s):
                if ch in '+-*':
                    for a in f(s[:i]):
                        for b in f(s[i+1:]):
                            res.append(a+b if ch=='+' else (a-b if ch=='-' else a*b))
            return res or [int(s)]
        return f(expression)
