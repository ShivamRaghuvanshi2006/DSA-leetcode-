class Solution:
    def countDistinct(self, n: int) -> int:
        s = str(n)
        L = len(s)
        ans = 0
        p = 1
        for l in range(1, L):
            p *= 9 if l > 1 else 9
            # actually 9**l; compute iteratively
        # recompute correctly
        ans = sum(pow(9, l) for l in range(1, L))
        for i, ch in enumerate(s):
            cur = ord(ch) - 48
            if i > 0 and '0' in s[:i]:
                break
            if cur > 1:
                ans += (cur - 1) * pow(9, L - i - 1)
            elif cur == 0:
                break
            # if cur == 1: add 0
        else:
            # loop completed without break -> check? for-else runs if no break
            pass
        if '0' not in s:
            ans += 1
        return ans