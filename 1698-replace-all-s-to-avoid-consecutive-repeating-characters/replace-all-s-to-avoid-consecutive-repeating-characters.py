class Solution:
    def modifyString(self, s: str) -> str:
        a=list(s)
        for i,c in enumerate(a):
            if c=='?':
                for ch in 'abcdefghijklmnopqrstuvwxyz':
                    if (i==0 or a[i-1]!=ch) and (i==len(a)-1 or a[i+1]!=ch):
                        a[i]=ch; break
        return ''.join(a)
