class Solution:
    def findDuplicateSubtrees(self, root):
        seen={}; res=[]
        def dfs(node):
            if not node: return 'null'
            s=f"{node.val},{dfs(node.left)},{dfs(node.right)}"
            if s in seen and seen[s]==1:
                res.append(node); seen[s]=2
            elif s not in seen:
                seen[s]=1
            return s
        dfs(root); return res
