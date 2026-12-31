class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        from collections import Counter
        cnt=Counter(); left=0; best=0
        for right,ch in enumerate(s):
            cnt[ch]+=1
            while cnt[ch]>2:
                cnt[s[left]]-=1; left+=1
            best=max(best,right-left+1)
        return best
