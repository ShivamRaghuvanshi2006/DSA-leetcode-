class Solution:
    def magicalString(self, n: int) -> int:
        s=[1,2,2]; i=2; nxt=1
        while len(s)<n:
            cnt=s[i]; i+=1
            for _ in range(cnt): s.append(nxt)
            nxt=3-nxt
        return s[:n].count(1)