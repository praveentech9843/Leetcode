class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        d={}
        b=[[] for i in range(len(nums)+1)]
        ans=[]
        for i in nums:
            d[i]=d.get(i,0)+1
        for i in d:
            b[d[i]].append(i)
        for i in range(len(b)-1,0,-1):
            for j in b[i]:
                ans.append(j)
                if len(ans)==k:
                    return ans