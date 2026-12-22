class Solution:
    def maximumTime(self, time: str) -> str:
        a=list(time)
        if a[0]=='?': a[0]='2' if a[1]=='?' or a[1] in '0123' else '1'
        if a[1]=='?': a[1]='3' if a[0]=='2' else '9'
        if a[3]=='?': a[3]='5'
        if a[4]=='?': a[4]='9'
        return ''.join(a)
