class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp=[float("inf")]*(amount+1)
        dp[0]=0
        for i in range(amount+1):
            for coin in coins:
                if coin<=i:

                    dp[i]=min(dp[i],1+dp[i-coin])
        if dp[amount]==float("inf"):
            return -1
        else:
            return dp[-1]