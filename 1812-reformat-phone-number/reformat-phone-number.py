class Solution:
    def reformatNumber(self, number: str) -> str:
        d=''.join(c for c in number if c.isdigit()); res=[]; i=0
        while len(d)-i>4:
            res.append(d[i:i+3]); i+=3
        rem=d[i:]
        if len(rem)==4: res+= [rem[:2],rem[2:]]
        else: res.append(rem)
        return '-'.join(res)
