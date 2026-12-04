class Solution:
    def countNodes(self, root):
        if not root:
            return 0
        def lh(n):
            h = 0
            while n:
                h += 1
                n = n.left
            return h
        def rh(n):
            h = 0
            while n:
                h += 1
                n = n.right
            return h
        l = lh(root)
        r = rh(root)
        if l == r:
            return (1 << l) - 1
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)