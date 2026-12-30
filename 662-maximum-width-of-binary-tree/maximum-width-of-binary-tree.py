from collections import deque
class Solution:
    def widthOfBinaryTree(self, root):
        if not root: return 0
        q=deque([(root,0)]); ans=0
        while q:
            base=q[0][1]; ans=max(ans,q[-1][1]-base+1)
            for _ in range(len(q)):
                node,idx=q.popleft()
                if node.left: q.append((node.left,2*idx))
                if node.right: q.append((node.right,2*idx+1))
        return ans
