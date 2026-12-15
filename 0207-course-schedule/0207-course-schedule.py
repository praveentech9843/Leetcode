from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph=[[] for i in range(numCourses)]
        indegree=[0]*(numCourses)
        for a,b in prerequisites:
            graph[b].append(a)
            indegree[a]+=1
        q=deque()
        for i in range(numCourses):
            if indegree[i]==0:
                q.append(i)
        c=0
        while q:
            node=q.popleft()
            c+=1
            for nei in graph[node]:
                indegree[nei]-=1
                if indegree[nei]==0:
                    q.append(nei)
        return c== numCourses