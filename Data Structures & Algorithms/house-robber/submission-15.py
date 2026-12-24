class Solution:
    def rob(self, nums: List[int]) -> int:
        
        dp = [0] * len(nums)
        rob1, rob2 = 0, 0

        for i in range(len(nums)):
            dp[i] = max(nums[i] + rob1, rob2)
            rob1 = rob2
            rob2 = dp[i]
            
        
        return max(dp)


        # house1, house2, house3, house4
        # rob1,   rob2,   max(nums[i] + rob1, rob2)
        #         rob1,   rob2,   max(nums[i] + rob1, rob2)
        


            


        

        