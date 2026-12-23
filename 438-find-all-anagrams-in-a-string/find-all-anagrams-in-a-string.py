class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        from collections import Counter
        need=Counter(p); window={}; res=[]; formed=0
        for i,ch in enumerate(s):
            window[ch]=window.get(ch,0)+1
            if window[ch]==need.get(ch,0): formed+=1
            if i>=len(p):
                out=s[i-len(p)]
                if window[out]==need.get(out,0): formed-=1
                window[out]-=1
            if formed==len(need): res.append(i-len(p)+1)
        return res
