class Solution:
    def sumGame(self, num: str) -> bool:
        n=len(num)//2
        s1=sum(int(c) for c in num[:n] if c!='?')
        s2=sum(int(c) for c in num[n:] if c!='?')
        q1=num[:n].count('?')
        q2=num[n:].count('?')
        return 2*(s1-s2)+9*(q1-q2)!=0
