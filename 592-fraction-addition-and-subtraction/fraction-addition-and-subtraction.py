import re, math
class Solution:
    def fractionAddition(self, expression: str) -> str:
        toks=re.findall('[+-]?\\d+/\\d+', expression)
        num=0; den=1
        for t in toks:
            a,b=t.split('/')
            a=int(a); b=int(b)
            num=num*b+a*den
            den=den*b
            g=math.gcd(num,den)
            num//=g; den//=g
        g=math.gcd(num,den)
        return f"{num//g}/{den//g}"
