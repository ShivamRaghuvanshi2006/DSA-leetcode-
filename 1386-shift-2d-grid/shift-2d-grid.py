class Solution:
    def shiftGrid(self, grid, k):
        m=len(grid); n=len(grid[0])
        N=m*n
        k%=N
        flat=[grid[i][j] for i in range(m) for j in range(n)]
        if k:
            flat=flat[-k:]+flat[:-k]
        return [flat[i*n:(i+1)*n] for i in range(m)]
