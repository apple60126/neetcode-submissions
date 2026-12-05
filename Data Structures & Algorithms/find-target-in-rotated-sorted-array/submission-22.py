class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums) - 1

        while l < r: 
            m = (r + l) // 2
            print(l, r, m, nums[m], nums[r])
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m
        pivot = l
    
        def bi_search(l, r):
            while l <= r:
                
                m = (l + r) // 2
                if nums[m] == target:
                    return m 
                elif nums[m] > target:
                    r = m - 1
                    
                    
                else:
                    l = m + 1
            return -1
        
        if bi_search(0, pivot) == -1:
            return bi_search(pivot, len(nums) - 1)
        return bi_search(0, pivot)
        


        
