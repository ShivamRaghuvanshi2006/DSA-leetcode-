class Solution:
    def printTree(self, root):
        def height(n):
            return -1 if not n else 1+max(height(n.left),height(n.right))
        h=height(root); m=h+1; n=2**(h+1)-1
        res=[[""]*n for _ in range(m)]
        def dfs(node,r,c):
            if not node: return
            res[r][c]=str(node.val)
            offset=2**(h-r-1)
            dfs(node.left,r+1,c-offset); dfs(node.right,r+1,c+offset)
        dfs(root,0,(n-1)//2); return res
