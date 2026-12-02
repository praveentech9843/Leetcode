class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = [[]]

        for i in range(len(nums)):
            temp = []

            for arr in res:
                for num in nums:
                    if num not in arr:
                        temp.append(arr + [num])

            res = temp

        return res