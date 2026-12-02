class Solution:
    def maxActiveSectionsAfterTrade(self, s: str) -> int:
        total=s.count('1')
        runs=[]
        i=0
        n=len(s)
        while i<n:
            j=i
            while j<n and s[j]==s[i]:
                j+=1
            runs.append((s[i],j-i))
            i=j
        best=0
        for k in range(len(runs)):
            if runs[k][0]=='1' and k-1>=0 and k+1<len(runs) and runs[k-1][0]=='0' and runs[k+1][0]=='0':
                best=max(best, runs[k-1][1]+runs[k+1][1])
        return total+best
