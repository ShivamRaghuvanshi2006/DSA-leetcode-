class Solution:
    def rob(self, root: TreeNode | None) -> int:
        if not root: return 0
        order=[]; stack=[root]
        while stack:
            n=stack.pop(); order.append(n)
            if n.left: stack.append(n.left)
            if n.right: stack.append(n.right)
        dp={}
        for n in reversed(order):
            l=dp.get(id(n.left),(0,0)) if n.left else (0,0)
            r=dp.get(id(n.right),(0,0)) if n.right else (0,0)
            rob=n.val+l[1]+r[1]; notrob=max(l)+max(r); dp[id(n)]=(rob,notrob)
        return max(dp[id(root)])