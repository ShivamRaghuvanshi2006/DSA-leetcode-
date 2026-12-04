class Solution:
    def getHint(self, secret, guess):
        from collections import Counter
        b=sum(a==c for a,c in zip(secret,guess))
        cs=Counter(secret);cg=Counter(guess)
        c=sum(min(cs[k],cg[k]) for k in cs)-b
        return f"{b}A{c}B"
