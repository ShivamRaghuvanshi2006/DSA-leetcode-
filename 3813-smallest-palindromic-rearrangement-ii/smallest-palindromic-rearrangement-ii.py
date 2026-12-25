class Solution:
    def smallestPalindrome(self, s: str, k: int) -> str:
        from collections import Counter
        cnt_all = Counter(s)
        half = [0]*26
        mid = ''
        for i,ch in enumerate('abcdefghijklmnopqrstuvwxyz'):
            c = cnt_all.get(ch,0)
            half[i] = c//2
            if c % 2:
                mid = ch
        def binom_capped(n, kk, cap):
            kk = min(kk, n-kk)
            res = 1
            for i in range(1, kk+1):
                res = res * (n-kk+i) // i
                if res > cap:
                    return cap+1
            return res
        def perms_capped(counts, cap):
            res = 1
            total = sum(counts)
            for c in counts:
                if c == 0:
                    continue
                limit = cap // res
                b = binom_capped(total, c, limit)
                res *= b
                if res > cap:
                    return cap+1
                total -= c
            return res
        out = []
        remaining = sum(half)
        if remaining == 0:
            return mid if k == 1 else ""
        for _ in range(remaining):
            found = False
            for i in range(26):
                if half[i] == 0:
                    continue
                half[i] -= 1
                ways = perms_capped(half, k)
                if ways >= k:
                    out.append(chr(97+i))
                    found = True
                    break
                k -= ways
                half[i] += 1
            if not found:
                return ""
        half_str = ''.join(out)
        return half_str + mid + half_str[::-1]
