class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        m=len(matrix)
        n=len(matrix[0])
        dp=[[0]*n for i in range(m)]
        for i in range(m):
            for j in range(n):
                if i==0:
                    dp[i][j]=matrix[i][j]
                elif j==0:
                    dp[i][j]=matrix[i][j]+min(dp[i-1][j],dp[i-1][j+1])
                elif j==n-1:
                    dp[i][j]=matrix[i][j]+min(dp[i-1][j],dp[i-1][j-1])    
                else:
                    dp[i][j]=matrix[i][j]+min(dp[i-1][j],dp[i-1][j+1],dp[i-1][j-1])
        return min(dp[m-1])                    