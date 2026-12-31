class Solution:
    def shortestBeautifulSubstring(self, s: str, k: int) -> str:
        best=None
        n=len(s)
        for i in range(n):
            cnt=0
            for j in range(i,n):
                if s[j]=='1':
                    cnt+=1
                if cnt==k:
                    sub=s[i:j+1]
                    if best is None or len(sub)<len(best) or (len(sub)==len(best) and sub<best):
                        best=sub
                    break
        return best if best is not None else ''
