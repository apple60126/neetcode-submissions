class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0

        for a in range(1, amount + 1):
            for c in coins:
                if a >= c:
                    dp[a] = min(dp[a], 1 + dp[a - c])
                    # say amt = 7
                    # a coin 4 exist (a - c >= 0; a - c = 3)
                    #amount 7 can be constructed using 4 and 3 (a-c)
            
        return dp[amount] if dp[amount] != amount + 1 else -1
        