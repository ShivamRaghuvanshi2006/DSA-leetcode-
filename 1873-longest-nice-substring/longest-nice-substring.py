class Solution:
    def longestNiceSubstring(self, s: str) -> str:
        best=''
        for i in range(len(s)):
            for j in range(i+len(best)+1,len(s)+1):
                sub=s[i:j]; st=set(sub)
                if all((c.upper() in st and c.lower() in st) for c in st): best=sub
        return best
