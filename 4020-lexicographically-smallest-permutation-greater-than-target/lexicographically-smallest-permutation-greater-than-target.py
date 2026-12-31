class Solution:
    def lexGreaterPermutation(self, s: str, target: str) -> str:
        from collections import Counter
        n=len(s)
        for pos in range(n-1,-1,-1):
            cnt=Counter(s)
            ok=True
            for ch in target[:pos]:
                cnt[ch]-=1
                if cnt[ch]<0:
                    ok=False; break
            if not ok:
                continue
            for code in range(ord(target[pos])+1,ord('z')+1):
                ch=chr(code)
                if cnt[ch]>0:
                    cnt[ch]-=1
                    rest=''.join(chr(c)*cnt[chr(c)] for c in range(ord('a'),ord('z')+1))
                    return target[:pos]+ch+rest
        return ''
