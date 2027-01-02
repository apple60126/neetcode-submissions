class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}
        for n in nums:
            dic[n] = 1 + dic.get(n, 0)
        
        bucket = [[] for i in range(len(nums) + 1)]
        for val, freq in dic.items():
            bucket[freq].append(val)
        
        res = []
        for i in range(len(nums), 0, -1):
            for val in bucket[i]:
                res.append(val)
                if len(res) == k:
                    return res


        