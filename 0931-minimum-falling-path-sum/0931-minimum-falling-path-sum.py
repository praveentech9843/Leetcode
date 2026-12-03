class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        n=len(matrix)
        for i in range(1,n):
            for j in range(n):
                m=matrix[i-1][j]
                if j>0:
                    m=min(m,matrix[i-1][j-1])
                if j<n-1:
                    m=min(m,matrix[i-1][j+1])
                matrix[i][j]+=m
        return min(matrix[-1])