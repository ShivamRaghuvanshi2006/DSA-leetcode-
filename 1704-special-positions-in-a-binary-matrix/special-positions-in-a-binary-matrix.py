class Solution:
    def numSpecial(self, mat: list[list[int]]) -> int:
        row=[sum(r) for r in mat]
        col=[sum(c) for c in zip(*mat)]
        return sum(1 for i in range(len(mat)) for j in range(len(mat[0])) if mat[i][j]==1 and row[i]==1 and col[j]==1)
