class Solution:
    def largestSumAfterKNegations(self, nums: list[int], k: int) -> int:
        for i in range(k):
            m=min(nums)
            ind=nums.index(m)
            nums[ind]=-nums[ind]
        return sum(nums)