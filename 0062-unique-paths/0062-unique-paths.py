class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        if m==1:
            return m
        dp=[[0]*n for i in range(m)]
        for i in range(m):
            for j in range(n):
                if i==0:
                    dp[i][j]=1
                if j==0:
                    dp[i][j]=1
                else:
                    dp[i][j]=dp[i-1][j]+dp[i][j-1]
        return dp[m-1][n-1]