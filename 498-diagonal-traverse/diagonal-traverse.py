class Solution:
    def findDiagonalOrder(self, mat):
        m,n=len(mat),len(mat[0])
        res=[]
        for d in range(m+n-1):
            diag=[]
            for i in range(m):
                j=d-i
                if 0<=j<n: diag.append(mat[i][j])
            if d%2==0: diag.reverse()
            res.extend(diag)
        return res
