import re
class Solution:
    def solveEquation(self, equation: str) -> str:
        def parse(side, sign):
            coeff=const=0
            terms=re.findall(r'[+-]?[^+-]+', side)
            for term in terms:
                if term.endswith('x'):
                    c=term[:-1]
                    coeff+=sign*(int(c) if c not in ('','+','-') else (-1 if c=='-' else 1))
                else:
                    const+=sign*int(term)
            return coeff,const
        left,right=equation.split('=')
        lc,lk=parse(left,1); rc,rk=parse(right,-1)
        coeff=lc+rc; const=lk+rk
        if coeff==0:
            return "Infinite solutions" if const==0 else "No solution"
        return f"x={-const//coeff}"
