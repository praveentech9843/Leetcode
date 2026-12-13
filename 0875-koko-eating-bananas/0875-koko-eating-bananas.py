class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left=1
        right=max(piles)
        while left<right:
            mid=(left+right)//2
            hour=0
            for num in piles:
                hour+=(num+mid-1)//mid
            if hour>h:
                left=mid+1
            elif hour<=h:
                right=mid
        return left