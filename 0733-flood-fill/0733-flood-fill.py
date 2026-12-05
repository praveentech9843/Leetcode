from collections import deque
class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        n=len(image)
        m=len(image[0])
        old=image[sr][sc]
        if old==color:
            return image
        q=deque([(sr,sc)])
        image[sr][sc]=color
        direction=[(-1,0),(1,0),(0,-1),(0,1)]
        while q:
            r,c=q.popleft()
            for dr,dc in direction:
                nr=r+dr
                nc=c+dc
                if 0<=nr<n and 0<=nc<m:
                    if image[nr][nc]==old:
                        image[nr][nc]=color
                        q.append((nr,nc))
        return image