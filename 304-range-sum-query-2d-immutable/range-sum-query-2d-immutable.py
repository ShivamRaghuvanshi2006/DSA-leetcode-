class NumMatrix:
    def __init__(self, matrix):
        m=len(matrix);n=len(matrix[0]) if m else 0
        self.pre=[[0]*(n+1) for _ in range(m+1)]
        for i in range(m):
            for j in range(n):
                self.pre[i+1][j+1]=self.pre[i+1][j]+self.pre[i][j+1]-self.pre[i][j]+matrix[i][j]
    def sumRegion(self, r1, c1, r2, c2):
        p=self.pre
        return p[r2+1][c2+1]-p[r1][c2+1]-p[r2+1][c1]+p[r1][c1]
