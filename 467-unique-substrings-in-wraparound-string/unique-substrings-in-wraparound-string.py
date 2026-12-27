class Solution:
    def findSubstringInWraproundString(self, s: str) -> int:
        best=[0]*26; cur=1
        for i,ch in enumerate(s):
            if i>0 and (ord(ch)-ord(s[i-1]))%26==1: cur+=1
            else: cur=1
            k=ord(ch)-97; best[k]=max(best[k],cur)
        return sum(best)