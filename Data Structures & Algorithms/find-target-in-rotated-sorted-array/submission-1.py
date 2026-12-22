class Solution:
    def search(self, nums: List[int], target: int) -> int:
        count = {}
        for i, v in enumerate(nums):
            count[v] = i

        if target in count:
            return count[target]

        else: return -1



            
            



