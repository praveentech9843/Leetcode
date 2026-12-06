from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n=len(grid)
        m=len(grid[0])
        count=0
        direction=[(-1,0),(1,0),(0,-1),(0,1)]
        for i in range(n):
            for j in range(m):
                if grid[i][j]=="1":
                    count+=1
                    q=deque([(i,j)])
                    grid[i][j]="0"
                    while q:
                        r,c=q.popleft()
                        for dr,dc in direction:
                            nr=dr+r
                            nc=dc+c
                            if 0<=nr<n and 0<=nc<m:
                                if grid[nr][nc]=="1":
                                    grid[nr][nc]="0"
                                    q.append((nr,nc))
        return count
