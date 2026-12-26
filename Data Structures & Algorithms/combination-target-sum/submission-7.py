class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]: 
        res = []

        def dfs(start, curr, diff):
            if diff == 0:
                res.append(curr)
                return
            if diff < 0:
                return
            
            for i in range(start, len(nums)):
                dfs(i, curr + [nums[i]], diff - nums[i])
        dfs(0, [], target)

        return res

        