class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        a=max(nums)
        for i in range(len(nums)):
            if a==nums[i]:
                return i
                break
        