from collections import deque
class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        graph=[[] for i in range(n)]
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        q=deque([source])
        visited=set()
        visited.add(source)
        while q:
            node=q.popleft()
            if node ==destination:
                return True
            for nei in graph[node]:
                if nei not in visited:
                    q.append(nei)
                    visited.add(nei)
        return False