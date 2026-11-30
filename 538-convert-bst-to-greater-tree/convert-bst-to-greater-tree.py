# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def convertBST(self, root):
        self.s=0
        def dfs(n):
            if not n: return
            dfs(n.right)
            self.s+=n.val
            n.val=self.s
            dfs(n.left)
        dfs(root)
        return root
