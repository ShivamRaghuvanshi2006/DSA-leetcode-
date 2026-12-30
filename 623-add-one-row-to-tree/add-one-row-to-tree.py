class Solution:
    def addOneRow(self, root, val: int, depth: int):
        if depth==1:
            node=TreeNode(val); node.left=root; return node
        def dfs(cur,d):
            if not cur: return
            if d==depth-1:
                left=TreeNode(val,cur.left,None); right=TreeNode(val,None,cur.right)
                cur.left,cur.right=left,right; return
            dfs(cur.left,d+1); dfs(cur.right,d+1)
        dfs(root,1); return root
