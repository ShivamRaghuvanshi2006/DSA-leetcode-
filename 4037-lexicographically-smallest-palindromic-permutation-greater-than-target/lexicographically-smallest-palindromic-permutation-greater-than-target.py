class Solution:
    def lexPalindromicPermutation(self, s: str, target: str) -> str:
        from collections import Counter
        cnt=Counter(s)
        odd=[c for c in cnt if cnt[c]%2==1]
        if len(odd)>1:
            return ''
        mid=odd[0] if odd else ''
        hc=Counter({c:cnt[c]//2 for c in cnt})
        h=len(s)//2
        def build(P):
            return P+mid+P[::-1]
        def smallest_greater(bound):
            nn=len(bound)
            for pos in range(nn-1,-1,-1):
                rem=Counter(hc)
                ok=True
                for ch in bound[:pos]:
                    rem[ch]-=1
                    if rem[ch]<0:
                        ok=False; break
                if not ok:
                    continue
                for code in range(ord(bound[pos])+1,ord('z')+1):
                    ch=chr(code)
                    if rem[ch]>0:
                        rem[ch]-=1
                        rest=''.join(chr(c)*rem[chr(c)] for c in range(ord('a'),ord('z')+1))
                        return bound[:pos]+ch+rest
            return None
        Tfirst=target[:h]
        if Counter(Tfirst)==hc:
            pal=build(Tfirst)
            if pal>target:
                return pal
        P=smallest_greater(Tfirst)
        if P is None:
            return ''
        return build(P)
