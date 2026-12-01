class Solution:
    def maxActiveSectionsAfterTrade(self, s: str) -> int:
        total=s.count('1')
        t='1'+s+'1'
        groups=[]
        c=1
        for i in range(1,len(t)):
            if t[i]==t[i-1]:
                c+=1
            else:
                groups.append((t[i-1],c))
                c=1
        groups.append((t[-1],c))
        best=0
        found=False
        for i in range(1,len(groups)-1):
            if groups[i][0]=='1' and groups[i-1][0]=='0' and groups[i+1][0]=='0':
                found=True
                if groups[i-1][1]+groups[i+1][1]>best:
                    best=groups[i-1][1]+groups[i+1][1]
        if not found:
            return total
        return total+best
