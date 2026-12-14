from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        n=len(grid)
        m=len(grid[0])
        q=deque([])
        fresh=0
        for i in range(n):
            for j in range(m):
                if grid[i][j]==2:
                    q.append((i,j,0))
                if grid[i][j]==1:
                    fresh+=1
        direction=[(-1,0),(1,0),(0,-1),(0,1)]
        step=0
        while q:
            r,c,step=q.popleft()
            for dr,dc in direction:
                nr=r+dr
                nc=c+dc
                if 0<=nr<n and 0<=nc<m:
                    if grid[nr][nc]==1:
                        grid[nr][nc]=2
                        fresh-=1
                        q.append((nr,nc,step+1))
        if fresh==0:
            return step
        else:
            return -1