from collections import deque
class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n=len(isConnected)
        visited=set()
        count=0
        for i in range(n):
            if i not in visited:
                count+=1
                q=deque([i])
                visited.add(i)
                while q:
                    node=q.popleft()
                    for j in range(n):
                        if isConnected[node][j]==1 and j not in visited:
                            visited.add(j)
                            q.append(j)
        return count