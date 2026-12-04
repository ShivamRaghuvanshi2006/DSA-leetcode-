class Solution:
    def maximalSquare(self, matrix):
        m = len(matrix)
        n = len(matrix[0])
        dp = [[0] * n for _ in range(m)]
        best = 0
        one = chr(49)
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == one:
                    if i == 0 or j == 0:
                        dp[i][j] = 1
                    else:
                        a = dp[i-1][j]
                        b = dp[i][j-1]
                        c = dp[i-1][j-1]
                        mm = a if a < b else b
                        mm = mm if mm < c else c
                        dp[i][j] = mm + 1
                    if dp[i][j] > best:
                        best = dp[i][j]
        return best * best