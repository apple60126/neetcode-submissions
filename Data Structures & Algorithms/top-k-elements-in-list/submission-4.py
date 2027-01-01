class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}
        for n in nums:
            dic[n] = 1 + dic.get(n, 0)
        
        ordered = sorted(dic.items(), key = lambda x:x[1], reverse = True)
        return [x[0] for x in ordered[:k]]

        