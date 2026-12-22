class Solution:
    def checkZeroOnes(self, s):
        best1 = best0 = cur1 = cur0 = 0
        one = chr(49)
        for c in s:
            if c == one:
                cur1 += 1
                cur0 = 0
                if cur1 > best1:
                    best1 = cur1
            else:
                cur0 += 1
                cur1 = 0
                if cur0 > best0:
                    best0 = cur0
        return best1 > best0