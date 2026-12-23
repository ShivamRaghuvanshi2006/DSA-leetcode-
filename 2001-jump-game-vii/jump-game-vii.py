class Solution:
    def canReach(self, s, minJump, maxJump):
        n = len(s)
        reach = [False] * n
        reach[0] = True
        cnt = 0
        zero = chr(48)
        for i in range(1, n):
            add = i - minJump
            if add >= 0 and reach[add]:
                cnt += 1
            rem = i - maxJump - 1
            if rem >= 0 and reach[rem]:
                cnt -= 1
            if s[i] == zero and cnt > 0:
                reach[i] = True
        return reach[n - 1]