from collections import Counter
import math
class Solution:
    def smallestPalindrome(self, s: str, k: int) -> str:
        INF=10**6+1
        c=Counter(s)
        mid=''
        half_cnt=[0]*26
        for ch,cnt in c.items():
            o=ord(ch)-97
            half_cnt[o]=cnt//2
            if cnt%2==1:
                mid=ch  # only one odd since palindrome; last wins but all same? actually only one odd possible
                # if multiple odds (shouldn't happen for palindrome), pick smallest? but input guarantees palindrome so one
        # if multiple odds due to guarantee single, ok. To be safe pick smallest odd? For palindrome only one odd. Keep as is.
        # Determine mid correctly: find char with odd count
        for ch in sorted(c):
            if c[ch]%2==1:
                mid=ch
                break
        total=sum(half_cnt)
        # helper capped comb
        def cap_comb(n,r):
            if r<0 or r>n: return 0
            r=min(r,n-r)
            if r==0: return 1
            res=1
            for i in range(1,r+1):
                res=res*(n-i+1)//i
                if res>=INF:
                    return INF
            return res
        def count_perm(cnts, rem):
            res=1
            r=rem
            for cnt in cnts:
                if cnt==0: continue
                cc=cap_comb(r,cnt)
                if cc>=INF:
                    return INF
                res*=cc
                if res>=INF:
                    return INF
                r-=cnt
            return res
        # quick check total
        if count_perm(half_cnt,total)<k:
            return ""
        res_half=[]
        rem=total
        cnts=half_cnt[:]
        for pos in range(total):
            for ch in range(26):
                if cnts[ch]==0: continue
                cnts[ch]-=1
                cnt=count_perm(cnts,rem-1)
                if cnt>=k:
                    res_half.append(chr(ch+97))
                    rem-=1
                    break
                else:
                    k-=cnt
                    cnts[ch]+=1
            else:
                return ""
        h=''.join(res_half)
        return h+mid+h[::-1]
