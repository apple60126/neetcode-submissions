class Solution:
    def rob(self, nums: List[int]) -> int:
        return max(nums[0], self.helper(nums[1:]), self.helper(nums[:-1]))

    def helper(self, nums):
        rob1, rob2 = 0, 0
        dp = [0] * len(nums)

        for i in range(len(nums)):
            dp[i] = max(nums[i] + rob1, rob2)
            rob1 = rob2
            rob2 = dp[i]
        return max(dp, default = 0)
