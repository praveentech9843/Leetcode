class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        while len(stones)>1:
            m1=max(stones)
            stones.remove(m1)
            m2=max(stones)
            stones.remove(m2)
            if m1!=m2:
                stones.append(abs(m2-m1))
        if len(stones)==1:
            return stones[0]
        else:
            return 0