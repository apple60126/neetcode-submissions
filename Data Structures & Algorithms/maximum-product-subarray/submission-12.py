class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curMin, curMax = 1,1
        res = float('-inf')
        for n in nums:
            tmp = curMin
            curMin = min(n, n * curMin, n * curMax)
            curMax = max(n, n * tmp, n * curMax)
            res = max(res, curMax)
        
        return res
        