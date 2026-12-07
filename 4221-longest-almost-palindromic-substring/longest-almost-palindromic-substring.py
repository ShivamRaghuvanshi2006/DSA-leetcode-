class Solution:
    def almostPalindromic(self, s: str) -> int:
        import numpy as np
        n = len(s)
        if n <= 2:
            return n
        a = np.frombuffer(s.encode(), dtype=np.uint8).astype(np.int32)
        rev = a[::-1].copy()
        is_pal = np.zeros((n, n), dtype=bool)
        np.fill_diagonal(is_pal, True)
        ar = np.arange(n)
        for length in range(2, n+1):
            m = n - length + 1
            r0 = ar[:m]
            c0 = r0 + length - 1
            eq = (a[r0] == a[c0])
            if length == 2:
                is_pal[r0, c0] = eq
            else:
                rr = r0 + 1
                cc = c0 - 1
                is_pal[r0, c0] = eq & is_pal[rr, cc]
        lcp = np.zeros((n+1, n+1), dtype=np.int32)
        for i in range(n-1, -1, -1):
            eq = (a[i] == rev[:n])
            nxt = lcp[i+1, 1:n+1]
            lcp[i, :n] = np.where(eq, nxt + 1, 0)
        for L in range(n, 1, -1):
            m = n - L + 1
            Ls = ar[:m]
            Rs = Ls + L - 1
            cols = (n - 1) - Rs
            t = lcp[Ls, cols]
            # cap
            # outer palindrome check
            rem = L - 2*t
            ok = rem <= 1
            if np.any(ok):
                return L
            aa = Ls + t
            bb = Rs - t
            # need is_pal[aa+1, bb] or is_pal[aa, bb-1]
            # valid where rem==2 -> always true after one deletion? rem==2 means inner len 2, deleting one leaves 1 -> true
            # so if rem<=2 -> true
            ok2 = rem <= 2
            if np.any(ok2):
                return L
            # otherwise check palindromes
            r1 = aa + 1
            # is_pal[r1, bb] where r1<=bb else True (already handled by rem<=2? rem>2 => bb-r1+1 = rem-1 >1 so valid indices)
            v1 = is_pal[r1, bb]
            v2 = is_pal[aa, bb-1]
            if np.any(v1 | v2):
                return L
        return 2