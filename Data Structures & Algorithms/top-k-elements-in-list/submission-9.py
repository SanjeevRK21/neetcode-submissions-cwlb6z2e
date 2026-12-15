class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for i in nums:
            count[i] = 1 + count.get(i,0)

        superset = []
        for key, values in count.items():
            superset.append([values, key])

        res = []
        supe = sorted(superset)
        for i in range(k):
            res.append(supe.pop()[1])
        return res
            

        
