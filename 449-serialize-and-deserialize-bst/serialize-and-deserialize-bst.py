# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:
    def serialize(self, root: TreeNode) -> str:
        vals=[]
        def dfs(node):
            if not node: return
            vals.append(str(node.val)); dfs(node.left); dfs(node.right)
        dfs(root)
        return ",".join(vals)
    def deserialize(self, data: str) -> TreeNode:
        if not data: return None
        vals=iter(data.split(","))
        def build(lo,hi):
            try: v=int(next(vals))
            except StopIteration: return None
            if not (lo<=v<=hi):
                # need pushback: handled by rebuilding with iterator wrapper below
                pass
            return v
        # iterative index version
        arr=list(map(int,data.split(","))); idx=[0]
        def rec(lo,hi):
            if idx[0]>=len(arr): return None
            v=arr[idx[0]]
            if not (lo<=v<=hi): return None
            idx[0]+=1; node=TreeNode(v); node.left=rec(lo,v); node.right=rec(v,hi); return node
        return rec(-10**18,10**18)
