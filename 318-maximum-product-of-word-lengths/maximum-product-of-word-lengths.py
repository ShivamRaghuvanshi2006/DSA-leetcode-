class Solution:
    def maxProduct(self, words: list[str]) -> int:
        ms=[]
        for w in words:
            m=0
            for c in w: m|=1<<(ord(c)-97)
            ms.append((m,len(w)))
        ans=0
        for i in range(len(ms)):
            for j in range(i+1,len(ms)):
                if ms[i][0]&ms[j][0]==0: ans=max(ans,ms[i][1]*ms[j][1])
        return ans