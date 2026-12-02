from collections import Counter
class Solution:
    def smallestPalindrome(self, s: str) -> str:
        c=Counter(s)
        mid=''
        half=[]
        for ch in sorted(c):
            cnt=c[ch]
            if cnt%2==1:
                mid=ch
            half.append(ch*(cnt//2))
        h=''.join(half)
        return h+mid+h[::-1]
