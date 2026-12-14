class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        n=len(grid)
        m=len(grid[0])
        direction=[(-1,0),(1,0),(0,-1),(0,1)]
        c=0
        for i in range(n):
            for j in range(m):
                if grid[i][j]==1:
                    for dr,dc in direction:
                        nr=i+dr
                        nc=j+dc
                        if nr<0 or nr>=n or nc<0 or nc>=m:
                            c+=1
                        elif grid[nr][nc]==0:
                            c+=1
        return c