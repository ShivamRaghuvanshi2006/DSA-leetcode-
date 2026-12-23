"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val, isLeaf, topLeft, topRight, bottomLeft, bottomRight):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: list[list[int]]) -> 'Node':
        def rec(r,c,size):
            v=grid[r][c]
            uniform=all(grid[i][j]==v for i in range(r,r+size) for j in range(c,c+size))
            if uniform:
                return Node(v==1,True,None,None,None,None)
            h=size//2
            return Node(True,False,rec(r,c,h),rec(r,c+h,h),rec(r+h,c,h),rec(r+h,c+h,h))
        return rec(0,0,len(grid))
