#input int array
#output int
#brute force n^2, 1
#sort nlogn, n
#dic n, n


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:


        seen = {} #val-index pair 

        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in seen:
                        return [seen[diff],i]
            seen[nums[i]] = i
        return []
