class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        #dp array is the smallest # of coins needed for the amount
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0

        for amt in range(1, (amount + 1)):
            for c in coins:
                if amt >= c:#there is a chance we can map amt using c
                    dp[amt] = min(dp[amt], dp[amt - c] + 1)
        return dp[amount] if dp[amount] != amount + 1 else -1
