class Solution:
    def constructMaximumBinaryTree(self, nums: list[int]):
        def build(lo,hi):
            if lo>hi: return None
            m=max(range(lo,hi+1),key=lambda i:nums[i])
            return TreeNode(nums[m],build(lo,m-1),build(m+1,hi))
        return build(0,len(nums)-1)
