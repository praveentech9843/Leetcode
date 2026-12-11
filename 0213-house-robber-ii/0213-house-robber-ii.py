class Solution:
    def rob(self, nums: list[int]) -> int:
        n=len(nums)
        if n==1:
            return nums[0]
        a=nums[:-1]
        b=nums[1:]
        dp1=[0]*(n-1)
        dp2=[0]*(n-1)
        dp1[0]=a[0]
        dp2[0]=b[0]
        if n == 2:
            return max(dp1[0], dp2[0])
        dp1[1]=max(a[0],a[1])
        dp2[1]=max(b[0],b[1]) 
        for i in range(2,n-1):
            dp1[i]=max(dp1[i-1],a[i]+dp1[i-2])
            dp2[i]=max(dp2[i-1],b[i]+dp2[i-2])
        return max(dp1[-1],dp2[-1])