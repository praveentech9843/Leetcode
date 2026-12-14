class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        ind=[0]*(n+1)
        out=[0]*(n+1)
        for u,v in trust:
            out[u]+=1
            ind[v]+=1
        ans=-1
        for i in range(1,n+1):
            if ind[i]==n-1 and out[i]==0:
                ans=i
                break
        return ans