class Solution:
    def findLUSlength(self, strs: list[str]) -> int:
        def is_sub(a, b):
            i=0
            for ch in b:
                if i<len(a) and a[i]==ch:
                    i+=1
            return i==len(a)
        strs.sort(key=len, reverse=True)
        for i, s in enumerate(strs):
            ok=True
            for j, t in enumerate(strs):
                if i==j: continue
                if is_sub(s, t):
                    ok=False
                    break
            if ok:
                return len(s)
        return -1
