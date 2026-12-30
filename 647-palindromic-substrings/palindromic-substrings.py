class Solution:
    def countSubstrings(self, s: str) -> int:
        n=len(s); cnt=0
        for c in range(2*n-1):
            l=c//2; r=l+(c%2)
            while l>=0 and r<n and s[l]==s[r]:
                cnt+=1; l-=1; r+=1
        return cnt
