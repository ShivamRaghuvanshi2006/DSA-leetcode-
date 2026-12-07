class Solution:
    def minMovesToCaptureTheQueen(self, a,b,c,d,e,f):
        # rook attacks?
        rook = False
        if a == e:
            # same row, check bishop between
            if not (c == a and min(b,f) < d < max(b,f)):
                rook = True
        if b == f:
            if not (d == b and min(a,e) < c < max(a,e)):
                rook = True
        # bishop attacks?
        bish = False
        if abs(c-e) == abs(d-f):
            # check rook blocks
            blocked = False
            # rook between c,e and on same diagonal
            if min(c,e) < a < max(c,e) and min(d,f) < b < max(d,f) and abs(a-c) == abs(b-d):
                blocked = True
            if not blocked:
                bish = True
        return 1 if (rook or bish) else 2