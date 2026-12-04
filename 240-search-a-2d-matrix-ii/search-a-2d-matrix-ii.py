class Solution:
    def searchMatrix(self, matrix, target):
        if not matrix or not matrix[0]:
            return False
        r=0
        c=len(matrix[0])-1
        while r<len(matrix) and c>=0:
            v=matrix[r][c]
            if v==target:
                return True
            elif v>target:
                c-=1
            else:
                r+=1
        return False
