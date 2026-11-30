class Solution:
    def intersect(self, t1, t2):
        if t1.isLeaf:
            return t1 if t1.val else t2
        if t2.isLeaf:
            return t2 if t2.val else t1
        tl=self.intersect(t1.topLeft,t2.topLeft)
        tr=self.intersect(t1.topRight,t2.topRight)
        bl=self.intersect(t1.bottomLeft,t2.bottomLeft)
        br=self.intersect(t1.bottomRight,t2.bottomRight)
        if tl.isLeaf and tr.isLeaf and bl.isLeaf and br.isLeaf and tl.val==tr.val==bl.val==br.val:
            from collections import namedtuple
            # need Node class; use type of t1
            n=type(t1)(tl.val, True, None, None, None, None)
            return n
        from collections import namedtuple as _nt
        n=type(t1)(False, False, tl, tr, bl, br)
        return n
