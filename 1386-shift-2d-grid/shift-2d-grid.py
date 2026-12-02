class Solution:
    def shiftGrid(self, grid: list[list[int]], k: int) -> list[list[int]]:
        m,n=len(grid),len(grid[0])
        tot=m*n
        k%=tot
        if k==0:
            return grid
        flat=[grid[i][j] for i in range(m) for j in range(n)]
        flat=flat[-k:]+flat[:-k]
        return [flat[i*n:(i+1)*n] for i in range(m)]
